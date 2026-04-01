"""
05 - Graph Manipulation
=======================
Demonstrates programmatic addition of entities and relations to an
existing knowledge graph.

Features tested:
- Adding new Entity objects to a KnowledgeGraph
- Adding new Relation objects to a KnowledgeGraph
- Using LiteralValue with typed data (xsd:integer, xsd:string)
- Serializing modified graphs to TTL and CQL
"""

import os

from dotenv import load_dotenv

# Load .env from project root (one level up from this sample directory)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from perseus_client import PerseusClient
from perseus_client.models import Entity, LiteralValue, Relation


def main():
    file_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "sample.txt")
    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)

    print("=" * 60)
    print("05 - Graph Manipulation")
    print("=" * 60)

    with PerseusClient() as client:
        print("\nBuilding initial graph...")
        kgs = client.build_graph(file_path=[file_path])
        kg = kgs[0]
        print(f"Initial entities: {len(kg.entities)}")
        print(f"Initial relations: {len(kg.relations)}")

        # --- Add a new entity ---
        print("\nAdding custom entity: Nobel Prize in Physics...")
        new_entity = Entity(
            uri="http://example.com/award/NobelPrizePhysics",
            types=["http://example.com/ontology/Award"],
            properties={
                "http://www.w3.org/2000/01/rdf-schema#label": LiteralValue(
                    value="Nobel Prize in Physics"
                ),
                "http://example.com/ontology/awardYear": LiteralValue(
                    value=1903,
                    datatype="http://www.w3.org/2001/XMLSchema#integer",
                ),
                "http://example.com/ontology/field": LiteralValue(
                    value="Physics",
                    datatype="http://www.w3.org/2001/XMLSchema#string",
                ),
            },
        )
        kg.entities.append(new_entity)

        # --- Add another entity ---
        print("Adding custom entity: Nobel Prize in Chemistry...")
        chem_entity = Entity(
            uri="http://example.com/award/NobelPrizeChemistry",
            types=["http://example.com/ontology/Award"],
            properties={
                "http://www.w3.org/2000/01/rdf-schema#label": LiteralValue(
                    value="Nobel Prize in Chemistry"
                ),
                "http://example.com/ontology/awardYear": LiteralValue(
                    value=1911,
                    datatype="http://www.w3.org/2001/XMLSchema#integer",
                ),
            },
        )
        kg.entities.append(chem_entity)

        # --- Add relations ---
        # Find Marie Curie's URI from existing entities
        curie_uri = None
        for entity in kg.entities:
            for key, val in entity.properties.items():
                if "label" in key.lower() and isinstance(val.value, str):
                    if "curie" in val.value.lower() or "marie" in val.value.lower():
                        curie_uri = entity.uri
                        break
            if curie_uri:
                break

        if curie_uri:
            print(f"\nFound Marie Curie at: {curie_uri}")
            print("Adding relation: Marie Curie --[wonAward]--> Nobel Prize in Physics")
            kg.relations.append(Relation(
                source_uri=curie_uri,
                target_uri="http://example.com/award/NobelPrizePhysics",
                predicate="http://example.com/ontology/wonAward",
                properties={
                    "http://example.com/ontology/year": LiteralValue(
                        value=1903,
                        datatype="http://www.w3.org/2001/XMLSchema#integer",
                    ),
                    "http://example.com/ontology/shared": LiteralValue(
                        value="true",
                        datatype="http://www.w3.org/2001/XMLSchema#boolean",
                    ),
                },
            ))

            print("Adding relation: Marie Curie --[wonAward]--> Nobel Prize in Chemistry")
            kg.relations.append(Relation(
                source_uri=curie_uri,
                target_uri="http://example.com/award/NobelPrizeChemistry",
                predicate="http://example.com/ontology/wonAward",
                properties={},
            ))
        else:
            print("\nNote: Could not find Marie Curie entity to link awards")

        print(f"\nFinal entities: {len(kg.entities)}")
        print(f"Final relations: {len(kg.relations)}")

        # --- Save modified graph ---
        ttl_path = os.path.join(output_dir, "modified_graph.ttl")
        cql_path = os.path.join(output_dir, "modified_graph.cql")

        kg.save_ttl(ttl_path)
        print(f"\nSaved TTL to: {ttl_path}")

        kg.save_cql(cql_path, strip_prefixes=True)
        print(f"Saved CQL to: {cql_path}")

    print("\nDone!")


if __name__ == "__main__":
    main()
