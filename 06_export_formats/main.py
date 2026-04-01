"""
06 - Export Formats
===================
Demonstrates all available export formats for knowledge graphs.

Features tested:
- to_ttl() / save_ttl() - Turtle/RDF format
- to_cql() / save_cql() - Cypher Query Language (with and without prefix stripping)
- to_json() - JSON dictionary
- TTLService: parse_ttl_to_knowledge_graph, to_ttl, save_ttl
- CQLService: to_cql, save_cql
"""

import json
import os

from dotenv import load_dotenv

# Load .env from project root (one level up from this sample directory)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from perseus_client import PerseusClient


def main():
    file_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "sample.txt")
    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)

    print("=" * 60)
    print("06 - Export Formats")
    print("=" * 60)

    with PerseusClient() as client:
        print("\nBuilding graph...")
        kgs = client.build_graph(file_path=[file_path])
        kg = kgs[0]

        # --- TTL (Turtle/RDF) ---
        print("\n--- TTL (Turtle/RDF) ---")
        ttl_string = kg.to_ttl()
        print(f"TTL string length: {len(ttl_string)} chars")
        print(f"Preview:\n{ttl_string[:400]}...")

        ttl_path = os.path.join(output_dir, "graph.ttl")
        kg.save_ttl(ttl_path)
        print(f"\nSaved to: {ttl_path}")

        # --- CQL (Cypher) with prefix stripping ---
        print("\n--- CQL (Cypher, strip_prefixes=True) ---")
        cql_stripped = kg.to_cql(strip_prefixes=True)
        print(f"CQL string length: {len(cql_stripped)} chars")
        print(f"Preview:\n{cql_stripped[:400]}...")

        cql_path_stripped = os.path.join(output_dir, "graph_stripped.cql")
        kg.save_cql(cql_path_stripped, strip_prefixes=True)
        print(f"\nSaved to: {cql_path_stripped}")

        # --- CQL without prefix stripping ---
        print("\n--- CQL (Cypher, strip_prefixes=False) ---")
        cql_full = kg.to_cql(strip_prefixes=False)
        print(f"CQL string length: {len(cql_full)} chars")
        print(f"Preview:\n{cql_full[:400]}...")

        cql_path_full = os.path.join(output_dir, "graph_full_prefixes.cql")
        kg.save_cql(cql_path_full, strip_prefixes=False)
        print(f"\nSaved to: {cql_path_full}")

        # --- JSON ---
        print("\n--- JSON ---")
        json_dict = kg.to_json()
        print(f"Top-level keys: {list(json_dict.keys())}")

        json_path = os.path.join(output_dir, "graph.json")
        with open(json_path, "w") as f:
            json.dump(json_dict, f, indent=2, default=str)
        print(f"Saved to: {json_path}")

        # --- TTLService: round-trip parse ---
        print("\n--- TTLService: Round-trip TTL parsing ---")
        reparsed = client.ttl.parse_ttl_to_knowledge_graph(ttl_string)
        print(f"Re-parsed entities: {len(reparsed.entities)}")
        print(f"Re-parsed relations: {len(reparsed.relations)}")
        print(f"Matches original: entities={len(reparsed.entities) == len(kg.entities)}, "
              f"relations={len(reparsed.relations) == len(kg.relations)}")

        # --- Raw TTL content from API ---
        print("\n--- Raw TTL Content ---")
        if kg.ttl_content:
            print(f"Raw TTL length: {len(kg.ttl_content)} chars")
            print(f"Preview:\n{kg.ttl_content[:300]}...")
        else:
            print("No raw TTL content available")

    print("\nDone!")


if __name__ == "__main__":
    main()
