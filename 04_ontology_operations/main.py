"""
04 - Ontology Operations
========================
Demonstrates low-level ontology management: upload, wait, find, and delete.

Features tested:
- OntologyService: upload_ontology, wait_for_ontology_upload, find_ontologies,
  find_ontology, delete_ontology
- OntologyStatus enum (PENDING, UPLOADED, FAILED)
- Content deduplication for ontologies
"""

import os

from dotenv import load_dotenv

# Load .env from project root (one level up from this sample directory)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from perseus_client import PerseusClient
from perseus_client.models import OntologyStatus


def main():
    ontology_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "ontology.ttl")

    print("=" * 60)
    print("04 - Ontology Operations")
    print("=" * 60)

    with PerseusClient() as client:
        # --- Upload ---
        print("\n1. Uploading ontology...")
        uploaded = client.ontology.upload_ontology(ontology_path)
        print(f"   Ontology ID: {uploaded.id}")
        print(f"   Name:        {uploaded.name}")
        print(f"   Status:      {uploaded.status}")

        # --- Wait for processing ---
        if uploaded.status == OntologyStatus.PENDING:
            print("\n2. Waiting for ontology processing...")
            processed = client.ontology.wait_for_ontology_upload(uploaded.id)
            print(f"   Status after wait: {processed.status}")
        else:
            print(f"\n2. Ontology already processed: {uploaded.status}")

        # --- Find by ID ---
        print("\n3. Finding ontology by ID...")
        found = client.ontology.find_ontology(uploaded.id)
        if found:
            print(f"   Found: {found.name} (status: {found.status})")
        else:
            print("   Not found!")

        # --- Find multiple ---
        print("\n4. Finding ontologies by ID list...")
        found_list = client.ontology.find_ontologies(ids=[uploaded.id])
        print(f"   Found {len(found_list)} ontology(ies)")
        for o in found_list:
            print(f"   - {o.name} ({o.id})")

        # --- Re-upload (deduplication) ---
        print("\n5. Re-uploading same ontology (testing deduplication)...")
        re_uploaded = client.ontology.upload_ontology(ontology_path)
        print(f"   Ontology ID: {re_uploaded.id}")
        same = re_uploaded.id == uploaded.id
        print(f"   Same as original: {same}")

        # --- Delete ---
        print("\n6. Deleting ontology...")
        client.ontology.delete_ontology(uploaded.id)
        print(f"   Deleted ontology: {uploaded.id}")

        # --- Verify deletion ---
        print("\n7. Verifying deletion...")
        verify = client.ontology.find_ontology(uploaded.id)
        print(f"   Ontology exists after delete: {verify is not None}")

    print("\nDone!")


if __name__ == "__main__":
    main()
