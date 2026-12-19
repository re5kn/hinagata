"""コマンドラインの入口。`app greet <name>` で動く。"""

import argparse
import sys

from app.core import greet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="app")
    sub = parser.add_subparsers(dest="command", required=True)
    p_greet = sub.add_parser("greet", help="あいさつを表示する")
    p_greet.add_argument("name")
    args = parser.parse_args(argv)

    if args.command == "greet":
        try:
            print(greet(args.name))
        except ValueError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
