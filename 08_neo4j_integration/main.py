"""
08 - Neo4j Integration
======================
Demonstrates pushing knowledge graphs directly to a Neo4j database.

Prerequisites:
- Neo4j instance running (local or remote)
- NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD set in .env

Features tested:
- kg.save_to_neo4j() - Push graph to Neo4j
- strip_prefixes parameter (True vs False)
- Neo4jService: execute_cql_string for raw Cypher queries
- Neo4jService: save_output_to_neo4j from CQL file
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
    print("08 - Neo4j Integration")
    print("=" * 60)

    neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    print(f"\nNeo4j URI: {neo4j_uri}")

    with PerseusClient() as client:
        print("\nBuilding graph...")
        kgs = client.build_graph(
            file_path=[file_path],
            ontology_path=ontology_path,
        )
        kg = kgs[0]
        print(f"Entities: {len(kg.entities)}")
        print(f"Relations: {len(kg.relations)}")

        # --- Save to Neo4j (stripped prefixes) ---
        print("\n1. Saving to Neo4j (strip_prefixes=True)...")
        try:
            kg.save_to_neo4j(strip_prefixes=True)
            print("   Success! Graph pushed to Neo4j with clean labels.")
        except Exception as e:
            print(f"   Error: {e}")
            print("   Make sure Neo4j is running and credentials are correct.")
            return

        # --- Execute raw CQL ---
        print("\n2. Querying Neo4j with raw Cypher...")
        try:
            result = client.neo4j.execute_cql_string(
                "MATCH (n) RETURN labels(n) AS labels, count(*) AS count"
            )
            print(f"   Query result: {result}")
        except Exception as e:
            print(f"   Error: {e}")

        # --- Save CQL to file, then load into Neo4j ---
        print("\n3. Saving CQL to file and loading into Neo4j...")
        cql_path = os.path.join(os.path.dirname(__file__), "output", "neo4j_import.cql")
        os.makedirs(os.path.dirname(cql_path), exist_ok=True)
        kg.save_cql(cql_path, strip_prefixes=True)
        print(f"   CQL saved to: {cql_path}")

        try:
            client.neo4j.save_output_to_neo4j(cql_path)
            print("   CQL file loaded into Neo4j successfully.")
        except Exception as e:
            print(f"   Error: {e}")

    print("\nDone!")
    print("\nTo explore the graph, open Neo4j Browser and run:")
    print("  MATCH (n)-[r]->(m) RETURN n, r, m LIMIT 50")


if __name__ == "__main__":
    main()
