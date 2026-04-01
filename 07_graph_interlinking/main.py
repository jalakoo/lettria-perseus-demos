"""
07 - Graph Interlinking
=======================
Demonstrates merging multiple knowledge graphs into a unified graph
with entity deduplication.

Features tested:
- build_graph() with multiple files
- KnowledgeGraph.interlink() static method
- interlinking_key_uri parameter
- immutable_properties parameter
- merge_properties_on_conflict parameter
- Entity deduplication across graphs
"""

import os

from dotenv import load_dotenv

# Load .env from project root (one level up from this sample directory)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from perseus_client import PerseusClient
from perseus_client.models import KnowledgeGraph


def main():
    person1_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "person1.txt")
    person2_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "person2.txt")
    ontology_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "ontology.ttl")
    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)

    print("=" * 60)
    print("07 - Graph Interlinking")
    print("=" * 60)

    with PerseusClient() as client:
        # --- Build graphs from multiple files ---
        print("\nBuilding graphs from two files...")
        knowledge_graphs = client.build_graph(
            file_path=[person1_path, person2_path],
            ontology_path=ontology_path,
        )

        print(f"\nGraphs built: {len(knowledge_graphs)}")
        for i, kg in enumerate(knowledge_graphs):
            print(f"\n  Graph {i + 1}:")
            print(f"    Entities: {len(kg.entities)}")
            print(f"    Relations: {len(kg.relations)}")
            for entity in kg.entities:
                for key, val in entity.properties.items():
                    if "label" in key.lower():
                        print(f"      - {val.value}")
                        break

        total_entities = sum(len(kg.entities) for kg in knowledge_graphs)
        total_relations = sum(len(kg.relations) for kg in knowledge_graphs)
        print(f"\n  Total (unmerged): {total_entities} entities, {total_relations} relations")

        # --- Interlink with default settings ---
        print("\n--- Interlinking (default settings) ---")
        merged_default = KnowledgeGraph.interlink(kbs=knowledge_graphs)
        print(f"Merged entities: {len(merged_default.entities)}")
        print(f"Merged relations: {len(merged_default.relations)}")
        print(f"Entities deduplicated: {total_entities - len(merged_default.entities)}")

        for entity in merged_default.entities:
            for key, val in entity.properties.items():
                if "label" in key.lower():
                    types = [t.split("/")[-1].split("#")[-1] for t in entity.types]
                    print(f"  - [{', '.join(types)}] {val.value}")
                    break

        # --- Interlink with merge_properties_on_conflict ---
        print("\n--- Interlinking (merge_properties_on_conflict=True) ---")
        merged_conflict = KnowledgeGraph.interlink(
            kbs=knowledge_graphs,
            merge_properties_on_conflict=True,
        )
        print(f"Merged entities: {len(merged_conflict.entities)}")
        print(f"Merged relations: {len(merged_conflict.relations)}")

        # --- Interlink with custom interlinking key ---
        print("\n--- Interlinking (custom interlinking_key_uri) ---")
        merged_custom = KnowledgeGraph.interlink(
            kbs=knowledge_graphs,
            interlinking_key_uri="http://www.w3.org/2000/01/rdf-schema#label",
            immutable_properties=["name", "hasName", "hasFullName"],
            merge_properties_on_conflict=False,
        )
        print(f"Merged entities: {len(merged_custom.entities)}")
        print(f"Merged relations: {len(merged_custom.relations)}")

        # --- Save merged graph ---
        ttl_path = os.path.join(output_dir, "merged_graph.ttl")
        merged_default.save_ttl(ttl_path)
        print(f"\nSaved merged graph to: {ttl_path}")

        cql_path = os.path.join(output_dir, "merged_graph.cql")
        merged_default.save_cql(cql_path)
        print(f"Saved merged CQL to: {cql_path}")

    print("\nDone!")


if __name__ == "__main__":
    main()
