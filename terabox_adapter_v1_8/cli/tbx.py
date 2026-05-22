import argparse
import json
from sync.scanner import index_source
from sync.link import link_objects
from sync.conflicts import detect_conflicts
from sync.planner import build_plan
from sync.executor import execute_plan, rollback_last
from sync.daemon import once, loop

def print_json(obj):
    print(json.dumps(obj, indent=2, sort_keys=True, default=str))

def main():
    parser = argparse.ArgumentParser(prog="tbx")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_index = sub.add_parser("index")
    p_index.add_argument("source", choices=["local", "github", "terabox", "chatgpt"])

    sub.add_parser("link")
    sub.add_parser("conflicts")
    sub.add_parser("plan")

    p_apply = sub.add_parser("apply")
    p_apply.add_argument("--dry-run", action="store_true")
    p_apply.add_argument("--confirm", action="store_true")

    p_daemon = sub.add_parser("daemon")
    p_daemon.add_argument("--dry-run", action="store_true")
    p_daemon.add_argument("--confirm", action="store_true")
    p_daemon.add_argument("--once", action="store_true")

    p_rb = sub.add_parser("rollback")
    p_rb.add_argument("--limit", type=int, default=10)

    args = parser.parse_args()

    if args.cmd == "index":
        print_json([dict(o) for o in index_source(args.source)])
    elif args.cmd == "link":
        print_json({"groups": link_objects()})
    elif args.cmd == "conflicts":
        print_json(detect_conflicts())
    elif args.cmd == "plan":
        print_json(build_plan())
    elif args.cmd == "apply":
        print_json(execute_plan(build_plan(), dry_run=not args.confirm))
    elif args.cmd == "daemon":
        if args.once:
            print_json(once(dry_run=not args.confirm))
        else:
            loop(dry_run=not args.confirm)
    elif args.cmd == "rollback":
        print_json(rollback_last(args.limit))

if __name__ == "__main__":
    main()
