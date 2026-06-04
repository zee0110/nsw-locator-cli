"""Command-line interface built with argparse (stdlib — no heavy deps)."""
import argparse
import sys

from nsw_locator import __version__, core


def _print_suburbs(suburbs) -> None:
    if not suburbs:
        print("No matches found.")
        return
    for s in suburbs:
        print(f"  {s.name:<20} {s.postcode}   ({s.latitude:.4f}, {s.longitude:.4f})")


def cmd_lookup(args) -> int:
    if args.postcode:
        results = core.find_by_postcode(args.query)
    else:
        results = core.find_by_name(args.query)
    print(f"Results for '{args.query}':")
    _print_suburbs(results)
    return 0 if results else 1


def cmd_distance(args) -> int:
    try:
        km = core.distance_between(args.suburb_a, args.suburb_b)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    print(f"Distance from {args.suburb_a} to {args.suburb_b}: {km:.1f} km")
    return 0


def cmd_nearest(args) -> int:
    try:
        results = core.nearest(args.suburb, n=args.count)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    print(f"{args.count} suburbs nearest to {args.suburb}:")
    for suburb, dist in results:
        print(f"  {suburb.name:<20} {dist:6.1f} km")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nsw-locator",
        description="Look up NSW suburbs, postcodes, and distances.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_lookup = sub.add_parser("lookup", help="Find suburbs by name or postcode")
    p_lookup.add_argument("query", help="Suburb name or postcode")
    p_lookup.add_argument("--postcode", action="store_true", help="Treat query as a postcode")
    p_lookup.set_defaults(func=cmd_lookup)

    p_dist = sub.add_parser("distance", help="Distance between two suburbs")
    p_dist.add_argument("suburb_a")
    p_dist.add_argument("suburb_b")
    p_dist.set_defaults(func=cmd_distance)

    p_near = sub.add_parser("nearest", help="Nearest suburbs to a given one")
    p_near.add_argument("suburb")
    p_near.add_argument("--count", type=int, default=3, help="How many to return")
    p_near.set_defaults(func=cmd_nearest)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
