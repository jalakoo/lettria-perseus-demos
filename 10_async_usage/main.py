"""
10 - Async Usage
================
Demonstrates the async interface for all major operations.

Features tested:
- PerseusClient as async context manager (async with)
- build_graph_async()
- Async file operations: upload_file_async, wait_for_file_upload_async,
  find_files_async, delete_file_async
- Async ontology operations: upload_ontology_async, wait_for_ontology_upload_async,
  find_ontologies_async, delete_ontology_async
- Async Neo4j: save_to_neo4j_async
- Async FalkorDB: save_to_falkordb_async
"""

import asyncio
import os

from dotenv import load_dotenv

# Load .env from project root (one level up from this sample directory)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from perseus_client import PerseusClient
from perseus_client.models import FileStatus, OntologyStatus


async def main():
    file_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "sample.txt")
    ontology_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "ontology.ttl")
    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)

    print("=" * 60)
    print("10 - Async Usage")
    print("=" * 60)

    async with PerseusClient() as client:
        # --- Async file upload ---
        print("\n1. Async file upload...")
        uploaded_file = await client.file.upload_file_async(file_path)
        print(f"   File ID: {uploaded_file.id} (status: {uploaded_file.status})")

        if uploaded_file.status == FileStatus.PENDING:
            processed_file = await client.file.wait_for_file_upload_async(uploaded_file.id)
            print(f"   After wait: {processed_file.status}")

        # --- Async ontology upload ---
        print("\n2. Async ontology upload...")
        uploaded_onto = await client.ontology.upload_ontology_async(ontology_path)
        print(f"   Ontology ID: {uploaded_onto.id} (status: {uploaded_onto.status})")

        if uploaded_onto.status == OntologyStatus.PENDING:
            processed_onto = await client.ontology.wait_for_ontology_upload_async(uploaded_onto.id)
            print(f"   After wait: {processed_onto.status}")

        # --- Async build graph ---
        print("\n3. Async build_graph...")
        kgs = await client.build_graph_async(
            file_path=[file_path],
            ontology_path=ontology_path,
            metadata={"pipeline": "async", "version": "1.0"},
        )
        kg = kgs[0]
        print(f"   Entities: {len(kg.entities)}")
        print(f"   Relations: {len(kg.relations)}")

        # --- Async find operations ---
        print("\n4. Async find operations...")
        found_files = await client.file.find_files_async(ids=[uploaded_file.id])
        print(f"   Found {len(found_files)} file(s)")

        found_ontos = await client.ontology.find_ontologies_async(ids=[uploaded_onto.id])
        print(f"   Found {len(found_ontos)} ontology(ies)")

        # --- Async export ---
        print("\n5. Async TTL export...")
        ttl_string = kg.to_ttl()
        print(f"   TTL length: {len(ttl_string)} chars")

        ttl_path = os.path.join(output_dir, "async_graph.ttl")
        kg.save_ttl(ttl_path)
        print(f"   Saved to: {ttl_path}")

        # --- Async Neo4j save (optional) ---
        print("\n6. Async Neo4j save (if configured)...")
        try:
            await kg.save_to_neo4j_async(strip_prefixes=True)
            print("   Success! Graph pushed to Neo4j asynchronously.")
        except Exception as e:
            print(f"   Skipped (Neo4j not available): {type(e).__name__}")

        # --- Async FalkorDB save (optional) ---
        print("\n7. Async FalkorDB save (if configured)...")
        try:
            await kg.save_to_falkordb_async()
            print("   Success! Graph pushed to FalkorDB asynchronously.")
        except Exception as e:
            print(f"   Skipped (FalkorDB not available): {type(e).__name__}")

        # --- Async cleanup ---
        print("\n8. Async cleanup...")
        await client.file.delete_file_async(uploaded_file.id)
        print(f"   Deleted file: {uploaded_file.id}")
        await client.ontology.delete_ontology_async(uploaded_onto.id)
        print(f"   Deleted ontology: {uploaded_onto.id}")

    print("\nDone!")


if __name__ == "__main__":
    asyncio.run(main())
