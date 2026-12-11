
# AI-assisted (ChatGPT), checked by me

import csv
import json
import sys
import argparse
from pathlib import Path

from models import Hub, make_parcel


def load_bookings(path):
    """Load valid bookings and collect rejected CSV rows."""
    hub = Hub("Tiruchirappalli")
    rejected = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)

        for line_number, row in enumerate(reader, start=1):
            if line_number == 1:
                continue

            if not row or all(not value.strip() for value in row):
                continue

            row = [value.strip() for value in row]

            if len(row) != 5:

                rejected.append({
                    "line": line_number,
                    "reason": "Expected 5 values"
                })
                continue

            parcel_id, sender, destination, weight, service = row

            try:
                weight_kg = float(weight)
            except ValueError:
                rejected.append({
                    "line": line_number,
                    "reason": "Weight must be a number"
                })
                continue

            try:
                parcel = make_parcel(
                    parcel_id,
                    sender,
                    destination,
                    weight_kg,
                    service
                )
                hub.add(parcel)

            except ValueError as error:
                rejected.append({
                    "line": line_number,
                    "reason": str(error)
                })

    return hub, rejected


def show_summary(hub, rejected):
    """Print a summary of the loaded bookings."""
    service_counts = {
        "express": 0,
        "fragile": 0,
        "standard": 0
    }

    for parcel in hub:
        service_counts[parcel.service.lower()] += 1

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(
        f"By service: express={service_counts['express']}, "
        f"fragile={service_counts['fragile']}, "
        f"standard={service_counts['standard']}"
    )


def export_bookings(hub, rejected, output_path):
    """Export booking details to a JSON file."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub]
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Wrote {output_path} ({len(hub)} parcels)")


def show_route(start, end, roads_path="data/roads.csv"):
    """Find and display the shortest route between two towns."""
    from algorithms import build_graph, shortest_route

    try:
        with open(roads_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            rows = []

            for row in reader:
                if not row or row[0].strip().lower() == "from":
                    continue

                if len(row) == 3:
                    start_town, end_town, km = row
                    rows.append(
                        (start_town.strip(), end_town.strip(), int(km))
                    )

        graph = build_graph(rows)
        distance, route = shortest_route(graph, start, end)

        if distance is None:
            print(f"No route from {start} to {end}")
        else:
            route_text = " -> ".join(route)
            print(f"{route_text} ({distance} km)")

    except FileNotFoundError:
        print(f"Error: file not found: {roads_path}")

    except ValueError as error:
        print(f"Error: {error}")


def main(argv=None):
    """Run the VPS command-line tool."""
    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("bookings")

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")

    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")
    route_parser.add_argument(
        "--roads",
        default="data/roads.csv"
    )

    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            hub, rejected = load_bookings(args.bookings)
            show_summary(hub, rejected)

        elif args.command == "export":
            hub, rejected = load_bookings(args.bookings)
            export_bookings(hub, rejected, args.output)

        elif args.command == "route":
            show_route(args.start, args.end, args.roads)

        return 0

    except FileNotFoundError:
        path = (
            args.bookings
            if args.command in ("summary", "export")
            else args.roads
        )
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
