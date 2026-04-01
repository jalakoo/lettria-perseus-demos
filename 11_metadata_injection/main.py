"""
11 - Metadata Injection
=======================
Demonstrates adding custom metadata to knowledge graphs at build time
and via service-level TTL/CQL manipulation.

Features tested:
- build_graph() with metadata parameter
- TTLService: add_metadata_to_ttl
- CQLService: add_metadata_to_cql
- refresh_graph parameter (force reprocessing)
"""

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
    print("11 - Metadata Injection")
    print("=" * 60)

    with PerseusClient() as client:
        # --- Build with metadata ---
        metadata = {
            "source_file": "sample.txt",
            "pipeline_version": "2.0",
            "department": "research",
            "processed_by": "perseus-sample-app",
        }

        print("\n1. Building graph with metadata...")
        print(f"   Metadata: {metadata}")
        kgs = client.build_graph(
            file_path=[file_path],
            metadata=metadata,
        )
        kg = kgs[0]
        print(f"   Entities: {len(kg.entities)}")
        print(f"   Relations: {len(kg.relations)}")

        # --- Check metadata in TTL output ---
        print("\n2. Checking metadata in TTL output...")
        ttl_string = kg.to_ttl()
        for key in metadata:
            if key in ttl_string:
                print(f"   Found '{key}' in TTL output")
            else:
                print(f"   '{key}' not found in TTL (may be embedded differently)")

        # --- TTLService: add_metadata_to_ttl ---
        print("\n3. Adding additional metadata via TTLService...")
        extra_metadata = {
            "review_status": "approved",
            "confidence_score": "0.95",
        }
        enriched_ttl = client.ttl.add_metadata_to_ttl(ttl_string, extra_metadata)
        print(f"   Original TTL length: {len(ttl_string)}")
        print(f"   Enriched TTL length: {len(enriched_ttl)}")

        ttl_path = os.path.join(output_dir, "enriched_graph.ttl")
        with open(ttl_path, "w") as f:
            f.write(enriched_ttl)
        print(f"   Saved enriched TTL to: {ttl_path}")

        # --- CQLService: add_metadata_to_cql ---
        print("\n4. Adding metadata to CQL output...")
        cql_string = kg.to_cql(strip_prefixes=True)
        enriched_cql = client.cql.add_metadata_to_cql(cql_string, extra_metadata)
        print(f"   Original CQL length: {len(cql_string)}")
        print(f"   Enriched CQL length: {len(enriched_cql)}")

        cql_path = os.path.join(output_dir, "enriched_graph.cql")
        with open(cql_path, "w") as f:
            f.write(enriched_cql)
        print(f"   Saved enriched CQL to: {cql_path}")

        # --- refresh_graph parameter ---
        print("\n5. Testing refresh_graph=True (force reprocessing)...")
        kgs_refreshed = client.build_graph(
            file_path=[file_path],
            metadata={"refresh_run": "true"},
            refresh_graph=True,
        )
        kg_refreshed = kgs_refreshed[0]
        print(f"   Refreshed entities: {len(kg_refreshed.entities)}")
        print(f"   Refreshed relations: {len(kg_refreshed.relations)}")

    print("\nDone!")


if __name__ == "__main__":
    main()
