"""
02 - Graph Building with Ontology
==================================
Demonstrates ontology-guided knowledge graph extraction.
An ontology constrains and guides what entities and relations are extracted.

Features tested:
- build_graph() with ontology_path parameter
- Ontology-guided entity/relation extraction
- Comparing results with and without ontology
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
    print("02 - Graph Building with Ontology")
    print("=" * 60)

    with PerseusClient() as client:
        # --- Without ontology ---
        print("\n--- Without Ontology ---")
        kgs_no_onto = client.build_graph(file_path=[file_path])
        kg_no_onto = kgs_no_onto[0]
        print(f"Entities: {len(kg_no_onto.entities)}")
        print(f"Relations: {len(kg_no_onto.relations)}")

        # --- With ontology ---
        print("\n--- With Ontology ---")
        kgs_with_onto = client.build_graph(
            file_path=[file_path],
            ontology_path=ontology_path,
        )
        kg_with_onto = kgs_with_onto[0]
        print(f"Entities: {len(kg_with_onto.entities)}")
        print(f"Relations: {len(kg_with_onto.relations)}")

        # --- Compare entity types ---
        print("\n--- Entity Types (with ontology) ---")
        type_counts = {}
        for entity in kg_with_onto.entities:
            for t in entity.types:
                type_name = t.split("/")[-1].split("#")[-1]
                type_counts[type_name] = type_counts.get(type_name, 0) + 1
        for type_name, count in sorted(type_counts.items()):
            print(f"  {type_name}: {count}")

        # --- Compare relation predicates ---
        print("\n--- Relation Predicates (with ontology) ---")
        pred_counts = {}
        for relation in kg_with_onto.relations:
            pred_name = relation.predicate.split("/")[-1].split("#")[-1]
            pred_counts[pred_name] = pred_counts.get(pred_name, 0) + 1
        for pred_name, count in sorted(pred_counts.items()):
            print(f"  {pred_name}: {count}")

        # --- Namespaces ---
        print(f"\nNamespaces: {kg_with_onto.namespaces}")

    print("\nDone!")


if __name__ == "__main__":
    main()
