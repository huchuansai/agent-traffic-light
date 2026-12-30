#!/usr/bin/env python3
"""Helper CLI for updating Antigravity conversation traffic-light titles.

Uses Antigravity's documented local Connect HTTP+JSON ConversationService
(ANTIGRAVITY_LS_ADDRESS, ANTIGRAVITY_CSRF_TOKEN, ANTIGRAVITY_CONVERSATION_ID)
with Python standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

STATE_TO_ICON = {
    "thinking": "🟡",
    "active": "🟡",
    "yellow": "🟡",
    "🟡": "🟡",
    "waiting": "🔴",
    "red": "🔴",
    "🔴": "🔴",
    "completed": "✅",
    "done": "✅",
    "green": "✅",
    "✅": "✅",
}

MANAGED_RE = re.compile(r"^\[(\d+)([🟡🔴✅🧩🔄])\]\s*(.*)$")


def get_env() -> tuple[str, str, str]:
    addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "").strip()
    csrf = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "").strip()
    cid = os.environ.get("ANTIGRAVITY_CONVERSATION_ID", "").strip()
    missing = [
        name
        for name, val in (
            ("ANTIGRAVITY_LS_ADDRESS", addr),
            ("ANTIGRAVITY_CSRF_TOKEN", csrf),
            ("ANTIGRAVITY_CONVERSATION_ID", cid),
        )
        if not val
    ]
    if missing:
        raise RuntimeError(f"missing env: {', '.join(missing)}")
    return addr, csrf, cid


def call_service(addr: str, csrf: str, method: str, payload: dict) -> dict:
    url = f"http://{addr}/product.v1.ConversationService/{method}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Connect-Protocol-Version": "1",
            "x-antigravity-csrf-token": csrf,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def extract_display_title(conv: dict) -> str:
    ann = conv.get("annotations") or {}
    st = conv.get("state") or {}
    return (ann.get("title") or st.get("summary") or "").strip()


def find_next_number(addr: str, csrf: str, include_archived: bool = True) -> int:
    max_num = 0
    token = ""
    while True:
        body: dict = {"pageSize": 100, "includeArchived": include_archived}
        if token:
            body["pageToken"] = token
        res = call_service(addr, csrf, "ListConversations", body)
        for conv in res.get("conversations") or []:
            m = MANAGED_RE.match(extract_display_title(conv))
            if m:
                max_num = max(max_num, int(m.group(1)))
        token = res.get("nextPageToken") or ""
        if not token:
            break
    return max_num + 1


def format_prefix(number: int, icon: str, width: int) -> str:
    return f"[{number:0{width}d}{icon}]"


def cmd_status(args: argparse.Namespace) -> int:
    addr, csrf, cid = get_env()
    target_id = args.conversation_id or cid
    conv = call_service(addr, csrf, "GetConversation", {"conversationId": target_id})
    title = extract_display_title(conv)
    m = MANAGED_RE.match(title)
    out = {
        "conversationId": target_id,
        "title": title,
        "managed": bool(m),
        "number": int(m.group(1)) if m else None,
        "icon": m.group(2) if m else None,
        "body": m.group(3) if m else title,
    }
    print(json.dumps(out, ensure_ascii=False))
    return 0


def cmd_set(args: argparse.Namespace) -> int:
    icon = args.icon or STATE_TO_ICON.get(args.state.strip().lower()) or STATE_TO_ICON.get(args.state.strip())
    if not icon:
        print(
            f"ERROR: unsupported state '{args.state}'. Use thinking|active|waiting|completed.",
            file=sys.stderr,
        )
        return 2

    addr, csrf, cid = get_env()
    target_id = args.conversation_id or cid
    conv = call_service(addr, csrf, "GetConversation", {"conversationId": target_id})
    current_title = extract_display_title(conv)
    m = MANAGED_RE.match(current_title)

    if m:
        num_str, _, existing_body = m.group(1), m.group(2), m.group(3).strip()
        number = args.number if args.number is not None else int(num_str)
        width = max(args.min_width, len(num_str))
        # Preserve existing managed title text unless --rename is explicitly set.
        if args.rename and args.title:
            body = args.title.strip()
        elif existing_body:
            body = existing_body
        else:
            body = (args.title or "Untitled task").strip()
    else:
        number = args.number if args.number is not None else find_next_number(addr, csrf)
        width = args.min_width
        # For a newly managed conversation, prefer caller-supplied title in the user's language.
        body = (args.title or current_title or "Untitled task").strip()

    new_title = f"{format_prefix(number, icon, width)} {body}".strip()

    # Skip redundant write when the rendered title is already identical (e.g. thinking -> active).
    if new_title == current_title and (conv.get("annotations") or {}).get("title") == new_title:
        print(f"UNCHANGED: {new_title}")
        return 0

    if args.dry_run:
        print(f"DRY_RUN: {new_title}")
        return 0

    upd = call_service(
        addr,
        csrf,
        "UpdateConversation",
        {"conversationId": target_id, "annotations": {"title": new_title}},
    )
    saved = (upd.get("annotations") or {}).get("title") or new_title
    print(f"UPDATED: {saved}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Fast Antigravity traffic-light conversation title helper."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_status = sub.add_parser("status", help="Inspect current conversation title state.")
    p_status.add_argument("--conversation-id", default="", help="Override conversation ID.")
    p_status.set_defaults(func=cmd_status)

    p_set = sub.add_parser("set", help="Set traffic-light state (auto-numbers new conversations).")
    p_set.add_argument(
        "state",
        help="Target state: thinking | active | waiting | completed (or 🟡 | 🔴 | ✅).",
    )
    p_set.add_argument(
        "title",
        nargs="?",
        default="",
        help="Short title in the user's language (used for new conversations, or with --rename).",
    )
    p_set.add_argument("--number", type=int, default=None, help="Explicit conversation number.")
    p_set.add_argument("--icon", default="", help="Custom status icon override.")
    p_set.add_argument("--min-width", type=int, default=2, help="Minimum zero-padded number width.")
    p_set.add_argument(
        "--rename",
        action="store_true",
        help="Replace existing managed title text with the supplied title.",
    )
    p_set.add_argument("--conversation-id", default="", help="Override conversation ID.")
    p_set.add_argument("--dry-run", action="store_true", help="Compute title without updating.")
    p_set.set_defaults(func=cmd_set)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except (RuntimeError, urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        print(f"FALLBACK: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
