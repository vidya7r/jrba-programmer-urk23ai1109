"""Command-line tools for Vaigai Parcel Service."""
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


# AI-assisted (ChatGPT)
def load_bookings(path):
    """Return valid bookings and rejected rows in file order."""
    hub = Hub("Tiruchirappalli")
    rejected = []
    with open(path, encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        next(reader, None)
        for row in reader:
            if not row or (len(row) == 1 and not row[0].strip()):
                continue
            try:
                if len(row) != 5:
                    raise ValueError(f"Expected 5 columns, got {len(row)}")
                code, sender, town, weight, service = (s.strip() for s in row)
                try:
                    kg = float(weight)
                except ValueError:
                    raise ValueError("Weight must be a number") from None
                hub.add(make_parcel(code, sender, town, kg, service))
            except ValueError as error:
                rejected.append({"line": reader.line_num, "reason": str(error)})
    return hub, rejected

def print_summary(hub, rejected):
    counts = Counter(p.service for p in hub)
    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print("By service: " + ", ".join(f"{s}={counts[s]}" for s in sorted(counts)))


def export_report(hub, rejected, output):
    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [p.to_dict() for p in hub],
    }
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Wrote {output} ({len(hub)} parcels)")

def print_route(roads, start, end):
    with open(roads, encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        next(reader, None)
        rows = []
        for row in reader:
            if not row:
                continue
            a, b, km = (s.strip() for s in row)
            distance = int(km)
            if distance < 0:
                raise ValueError(f"Negative distance on line {reader.line_num}")
            rows.append((a, b, distance))
    km, path = shortest_route(build_graph(rows), start, end)
    if km is None:
        print(f"No route from {start} to {end}")
    else:
        print(f"{' -> '.join(path)} ({km} km)")

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    summary = commands.add_parser("summary", help="Check a bookings CSV")
    summary.add_argument("bookings")
    export = commands.add_parser("export", help="Save a JSON report")
    export.add_argument("bookings")
    export.add_argument("output")
    route = commands.add_parser("route", help="Find the shortest route")
    route.add_argument("start")
    route.add_argument("end")
    route.add_argument("--roads", default="data/roads.csv")
    args = parser.parse_args(argv)
    try:
        if args.command == "route":
            print_route(args.roads, args.start, args.end)
        else:
            hub, rejected = load_bookings(args.bookings)
            if args.command == "summary":
                print_summary(hub, rejected)
            else:
                export_report(hub, rejected, args.output)
    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename}", file=sys.stderr)
        return 1
    except (OSError, ValueError, csv.Error) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
