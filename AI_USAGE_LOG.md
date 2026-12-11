# AI Usage Log

## Entry 1: Searching and Sorting Algorithms
- **Prompt:** Help me implement searching and sorting algorithms in Python for the parcel service assessment.
- **AI Contribution:** Suggested algorithm implementations and explanations.
- **Verification:** Ran the provided algorithm tests and checked search and sorting outputs.
- **Result:** Correct after testing and adjustments.

## Entry 2: Shortest Route Calculation
- **Prompt:** Help me implement Dijkstra's shortest path algorithm for a road network.
- **AI Contribution:** Suggested a graph representation and priority queue approach.
- **Verification:** Tested routes, same-town cases, unknown towns, and unreachable destinations.
- **Result:** Correct after testing.

## Entry 3: Object-Oriented Parcel Classes
- **Prompt:** Help me design parcel classes, inheritance, and a Hub class in Python.
- **AI Contribution:** Suggested class structure, validation, parcel types, and status handling.
- **Verification:** Ran tests for parcel creation, charges, status transitions, and Hub operations.
- **Result:** Correct after testing and adjustments.

## Entry 4: CSV and CLI Implementation
- **Prompt:** Help me implement a command-line interface to summarize bookings, export JSON, and find routes.
- **AI Contribution:** Suggested command structure, CSV processing, and error handling.
- **Verification:** Ran summary, export, valid route, no-route, and missing-file commands.
- **Result:** Correct after testing.

## Entry 5: Billing Bug Fixes
- **Prompt:** Help me identify and fix billing bugs one at a time, using tests before each fix.
- **AI Contribution:** Explained the causes of rounding, chargeable weight, parsing, discount, mutable default, and invoice subtotal bugs.
- **Verification:** Added individual regression tests, observed failures before fixes, and ran pytest after each fix.
- **Result:** All six billing bugs fixed and tested.

## Entry 6: Project Documentation and CI
- **Prompt:** Help me prepare BUGS.md, README.md, requirements.txt, and a GitHub Actions workflow.
- **AI Contribution:** Suggested documentation structure and automated test workflow configuration.
- **Verification:** Reviewed file locations and ran the local pytest suite.
- **Result:** Documentation and workflow files prepared; CI still needs verification on GitHub.

## Reflection
AI helped me understand implementation ideas, debug errors, and prepare documentation. I did not rely only on generated code; I ran tests and checked outputs before committing changes. I learned to use failing tests to identify bugs and passing tests to verify fixes. I am responsible for reviewing and understanding the final code.