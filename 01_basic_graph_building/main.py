"""
01 - Basic Graph Building
=========================
Demonstrates the simplest use case: converting a text file into a knowledge graph.

Features tested:
- PerseusClient initialization (sync context manager)
- build_graph() with a single file
- Inspecting KnowledgeGraph entities, relations, and documents
- to_json() export
"""

import json
import os
import sys

from dotenv import load_dotenv

# Load .env from project root (one level up from this sample directory)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from perseus_client import PerseusClient


def main():
    file_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "sample.txt")

    print("=" * 60)
    print("01 - Basic Graph Building")
    print("=" * 60)

    with PerseusClient() as client:
        print(f"\nProcessing: {file_path}")
        knowledge_graphs = client.build_graph(file_path=[file_path])

        kg = knowledge_graphs[0]

        # --- Entities ---
        print(f"\nEntities found: {len(kg.entities)}")
        for entity in kg.entities:
            type_names = [t.split("/")[-1].split("#")[-1] for t in entity.types]
            label = None
            for key, val in entity.properties.items():
                if "label" in key.lower():
                    label = val.value
                    break
            print(f"  - [{', '.join(type_names)}] {label or entity.uri}")

        # --- Relations ---
        print(f"\nRelations found: {len(kg.relations)}")
        for relation in kg.relations:
            predicate_name = relation.predicate.split("/")[-1].split("#")[-1]
            print(f"  - {relation.source_uri.split('/')[-1]} "
                  f"--[{predicate_name}]--> "
                  f"{relation.target_uri.split('/')[-1]}")

        # --- Documents ---
        print(f"\nDocuments: {len(kg.documents)}")
        for doc in kg.documents:
            print(f"  - ID: {doc.id}")
            print(f"    Content preview: {doc.content[:100]}...")

        # --- JSON export ---
        json_output = kg.to_json()
        print(f"\nJSON export keys: {list(json_output.keys())}")
        print(f"JSON preview:\n{json.dumps(json_output, indent=2, default=str)[:500]}...")

    print("\nDone!")


if __name__ == "__main__":
    main()
