"""
09 - FalkorDB Integration
=========================
Demonstrates pushing knowledge graphs directly to a FalkorDB instance.

Prerequisites:
- FalkorDB instance running (local or remote)
- FALKORDB_HOST, FALKORDB_PORT, FALKORDB_GRAPH_NAME set in .env

Features tested:
- kg.save_to_falkordb() - Push graph to FalkorDB
- FalkorDBService: execute_cql_string for raw Cypher queries
- FalkorDBService: save_output_to_falkordb from CQL file
"""

import os

from dotenv import load_dotenv

# Load .env from project root (one level up from this sample directory)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from perseus_client import PerseusClient


def main():
    file_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "sample.txt")
    ontology_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "ontology.ttl")

    print("=" * 60)
    print("09 - FalkorDB Integration")
    print("=" * 60)

    falkordb_host = os.getenv("FALKORDB_HOST", "localhost")
    falkordb_port = os.getenv("FALKORDB_PORT", "6379")
    graph_name = os.getenv("FALKORDB_GRAPH_NAME", "perseus_graph")
    print(f"\nFalkorDB: {falkordb_host}:{falkordb_port} (graph: {graph_name})")

    with PerseusClient() as client:
        print("\nBuilding graph...")
        kgs = client.build_graph(
            file_path=[file_path],
            ontology_path=ontology_path,
        )
        kg = kgs[0]
        print(f"Entities: {len(kg.entities)}")
        print(f"Relations: {len(kg.relations)}")

        # --- Save to FalkorDB ---
        print("\n1. Saving to FalkorDB...")
        try:
            kg.save_to_falkordb()
            print("   Success! Graph pushed to FalkorDB.")
        except Exception as e:
            print(f"   Error: {e}")
            print("   Make sure FalkorDB is running and credentials are correct.")
            return

        # --- Execute raw CQL ---
        print("\n2. Querying FalkorDB with raw Cypher...")
        try:
            result = client.falkordb.execute_cql_string(
                "MATCH (n) RETURN labels(n) AS labels, count(*) AS count"
            )
            print(f"   Query result: {result}")
        except Exception as e:
            print(f"   Error: {e}")

        # --- Save CQL to file, then load into FalkorDB ---
        print("\n3. Saving CQL to file and loading into FalkorDB...")
        cql_path = os.path.join(os.path.dirname(__file__), "output", "falkordb_import.cql")
        os.makedirs(os.path.dirname(cql_path), exist_ok=True)
        kg.save_cql(cql_path, strip_prefixes=True)
        print(f"   CQL saved to: {cql_path}")

        try:
            client.falkordb.save_output_to_falkordb(cql_path)
            print("   CQL file loaded into FalkorDB successfully.")
        except Exception as e:
            print(f"   Error: {e}")

    print("\nDone!")
    print("\nTo explore the graph, connect to FalkorDB and run:")
    print("  GRAPH.QUERY perseus_graph \"MATCH (n)-[r]->(m) RETURN n, r, m LIMIT 50\"")


if __name__ == "__main__":
    main()
