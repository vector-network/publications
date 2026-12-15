"""Verify the published OpenAlex (CC0) citation graph with Python's standard library."""

import argparse
import base64
import binascii
import json
import re
import struct
from pathlib import Path


GRAPH_SCRIPT = re.compile(
    r'\s*(?:/\*.*?\*/\s*)?'
    r'window\.VECTOR_GRAPHS = window\.VECTOR_GRAPHS \|\| \{\};\s*'
    r'window\.VECTOR_GRAPHS\["citations"\] = (\{.*\});\s*',
    re.DOTALL,
)


def read_graph(path):
    match = GRAPH_SCRIPT.fullmatch(path.read_text(encoding="utf-8"))
    if match is None:
        raise ValueError("Expected a citations graph assignment containing a JSON object")
    return json.loads(match.group(1))


def unpack_field(graph, field, format_string, count):
    encoded = graph.get(field)
    if not isinstance(encoded, str):
        raise ValueError(f"Expected a base64 string in {field}")
    try:
        data = base64.b64decode(encoded, validate=True)
    except (binascii.Error, ValueError) as error:
        raise ValueError(f"Invalid base64 in {field}") from error
    expected_size = struct.calcsize(format_string) * count
    if len(data) != expected_size:
        raise ValueError(f"Expected {expected_size} decoded bytes in {field}, found {len(data)}")
    return list(struct.iter_unpack(format_string, data))


def component_size(adjacency):
    seen = {0}
    pending = [0]
    while pending:
        neighbors = adjacency[pending.pop()] - seen
        seen.update(neighbors)
        pending.extend(neighbors)
    return len(seen)


def check_graph(graph):
    nodes, links = graph.get("n"), graph.get("m")
    if type(nodes) is not int or type(links) is not int or (nodes, links) != (1998, 7710):
        raise ValueError(f"Expected 1,998 nodes and 7,710 links, found n={nodes!r}, m={links!r}")
    if "attrLabels" not in graph or graph["attrLabels"] is not None:
        raise ValueError("Expected publication years as numeric attributes")

    unpack_field(graph, "pos", "<HH", nodes)
    degrees = unpack_field(graph, "deg", "<H", nodes)
    years = [year for (year,) in unpack_field(graph, "attr", "<H", nodes)]
    reaches = unpack_field(graph, "reach", "<H", nodes)
    edges = unpack_field(graph, "edges", "<HH", links)

    adjacency = [set() for _ in range(nodes)]
    for first, second in edges:
        if first >= nodes or second >= nodes or first == second:
            raise ValueError(f"Invalid link between nodes {first} and {second}")
        if second in adjacency[first]:
            raise ValueError(f"Duplicate link between nodes {first} and {second}")
        adjacency[first].add(second)
        adjacency[second].add(first)

    connected = component_size(adjacency)
    if connected != nodes:
        raise ValueError(f"Expected one connected component, node 0 reaches {connected} of {nodes} nodes")

    max_degree = max_reach = 0
    for node, neighbors in enumerate(adjacency):
        degree = len(neighbors)
        if degrees[node] != (degree,):
            raise ValueError(f"Incorrect degree at node {node}: expected {degree}, found {degrees[node][0]}")
        within_two_steps = neighbors.copy()
        for neighbor in neighbors:
            within_two_steps.update(adjacency[neighbor])
        within_two_steps.discard(node)
        reach = len(within_two_steps)
        if reaches[node] != (reach,):
            raise ValueError(f"Incorrect two-step reach at node {node}: expected {reach}, found {reaches[node][0]}")
        max_degree = max(max_degree, degree)
        max_reach = max(max_reach, reach)

    # Zero represents an unknown publication year in the graph format.
    known_years = [year for year in years if year != 0]
    unknown_years = nodes - len(known_years)
    if unknown_years != 3:
        raise ValueError(f"Expected 3 unknown publication years, found {unknown_years}")

    metrics = {
        "Links per node": f"{links / nodes:.2f}",
        "Maximum degree": max_degree,
        "Maximum two-step reach": max_reach,
        "Publication years": f"{min(known_years)} to {max(known_years)}",
    }
    expected = {
        "Links per node": "3.86",
        "Maximum degree": 259,
        "Maximum two-step reach": 747,
        "Publication years": "1946 to 2025",
    }
    for metric, value in metrics.items():
        if value != expected[metric]:
            raise ValueError(f"{metric}: expected {expected[metric]}, found {value}")

    print(f"Verified {nodes:,} nodes and {links:,} undirected links in one connected component.")
    for metric, value in metrics.items():
        print(f"{metric}: {value}")
    print(f"Unknown publication years: {unknown_years}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "graph", type=Path, nargs="?", default=Path(__file__).with_name("graph-citations.js"),
        help="path to the citation graph (default: graph-citations.js beside this script)",
    )
    args = parser.parse_args()
    try:
        check_graph(read_graph(args.graph))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Graph check failed: {error}\n")


if __name__ == "__main__":
    main()
