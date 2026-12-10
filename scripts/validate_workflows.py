#!/usr/bin/env python3
"""Check repository workflow exports without executing their nodes."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIRS = ("MAP2_20_agents", "MAP3_50_agents", "tapline", "business-hub")


def validate(path):
    workflow = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(workflow, dict):
        raise ValueError("expected a workflow object")
    if workflow.get("active", False) is not False:
        raise ValueError("workflow exports must be inactive")

    nodes = workflow.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        raise ValueError("missing workflow nodes")

    names, ids = set(), set()
    for node in nodes:
        if not isinstance(node, dict):
            raise ValueError("expected a node object")
        for field in ("name", "id", "type"):
            if not isinstance(node.get(field), str) or not node[field].strip():
                raise ValueError(f"node has missing or invalid {field}")
        if node["name"] in names or node["id"] in ids:
            raise ValueError(f"duplicate node name or ID: {node['name']}")
        names.add(node["name"])
        ids.add(node["id"])

    connections = workflow.get("connections")
    if not isinstance(connections, dict):
        raise ValueError("missing or invalid connections")
    for source, channels in connections.items():
        if source not in names or not isinstance(channels, dict):
            raise ValueError(f"invalid connection source: {source}")
        for outputs in channels.values():
            if not isinstance(outputs, list):
                raise ValueError(f"invalid outputs for {source}")
            for links in outputs:
                if links is None:  # n8n can serialize unused output slots as null.
                    continue
                if not isinstance(links, list):
                    raise ValueError(f"invalid links for {source}")
                for link in links:
                    if not isinstance(link, dict) or link.get("node") not in names:
                        raise ValueError(f"connection from {source} has an unknown target")


def main():
    exports = []
    for directory in WORKFLOW_DIRS:
        paths = sorted((ROOT / directory).rglob("*.json"))
        if not paths:
            print(f"No workflow JSON files found in {directory}", file=sys.stderr)
            return 1
        exports.extend(paths)

    failed = 0
    for path in exports:
        try:
            validate(path)
        except (OSError, ValueError, TypeError) as error:
            print(f"{path.relative_to(ROOT)}: {error}", file=sys.stderr)
            failed += 1
    if failed:
        print(f"{failed} of {len(exports)} workflow exports failed validation.")
        return 1
    print(f"Validated {len(exports)} workflow exports.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
