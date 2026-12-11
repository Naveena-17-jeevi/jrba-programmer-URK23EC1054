# Vaigai Parcel Service (VPS)

## Project Summary
A Python-based parcel service management system developed for the Software Programmer assessment. It manages parcel bookings, calculates billing charges, validates CSV records, and finds shortest delivery routes between towns.

## Technologies Used
- Python 3.11
- pytest
- Git and GitHub Actions

## Features
- Binary search, merge sort, duplicate detection, and top-k parcel selection
- Dijkstra's algorithm for shortest route calculation
- Object-oriented parcel classes and hub management
- CSV booking validation and summary
- JSON report export
- Parcel billing, discounts, and GST calculation
- Automated tests using pytest

## How to Run

Activate the virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

Run the booking summary:

```bash
python vps.py summary data/bookings.csv
```

Export bookings to JSON:

```bash
python vps.py export data/bookings.csv out/report.json
```

Find the shortest route:

```bash
python vps.py route Tiruchirappalli Madurai
```

Run the tests:

```bash
python -m pytest -v
```

## Project Structure

- `algorithms.py` – Searching, sorting, graph, and shortest route algorithms
- `models.py` – Parcel classes and Hub management
- `billing.py` – Parcel billing and invoice calculations
- `vps.py` – Command-line interface
- `data/` – Booking and road CSV files
- `tests/` – Automated test cases
- `bench.py` – Algorithm performance benchmark
- `COMPLEXITY.md` – Algorithm complexity analysis
- `BUGS.md` – Billing bug documentation
- `.github/workflows/tests.yml` – GitHub Actions test workflow