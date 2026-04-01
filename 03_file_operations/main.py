"""
03 - File Operations
====================
Demonstrates low-level file management: upload, wait, find, and delete.

Features tested:
- FileService: upload_file, wait_for_file_upload, find_files, find_file, delete_file
- FileStatus enum (PENDING, UPLOADED, FAILED)
- Content deduplication (re-uploading same file)
"""

import os

from dotenv import load_dotenv

# Load .env from project root (one level up from this sample directory)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from perseus_client import PerseusClient
from perseus_client.models import FileStatus


def main():
    file_path = os.path.join(os.path.dirname(__file__), "..", "00_sources", "sample.txt")

    print("=" * 60)
    print("03 - File Operations")
    print("=" * 60)

    with PerseusClient() as client:
        # --- Upload ---
        print("\n1. Uploading file...")
        uploaded = client.file.upload_file(file_path)
        print(f"   File ID:  {uploaded.id}")
        print(f"   Name:     {uploaded.name}")
        print(f"   Status:   {uploaded.status}")

        # --- Wait for processing ---
        if uploaded.status == FileStatus.PENDING:
            print("\n2. Waiting for upload processing...")
            processed = client.file.wait_for_file_upload(uploaded.id)
            print(f"   Status after wait: {processed.status}")
        else:
            print(f"\n2. File already processed: {uploaded.status}")

        # --- Find by ID ---
        print("\n3. Finding file by ID...")
        found = client.file.find_file(uploaded.id)
        if found:
            print(f"   Found: {found.name} (status: {found.status})")
        else:
            print("   Not found!")

        # --- Find multiple ---
        print("\n4. Finding files by ID list...")
        found_list = client.file.find_files(ids=[uploaded.id])
        print(f"   Found {len(found_list)} file(s)")
        for f in found_list:
            print(f"   - {f.name} ({f.id})")

        # --- Re-upload (deduplication) ---
        print("\n5. Re-uploading same file (testing deduplication)...")
        re_uploaded = client.file.upload_file(file_path)
        print(f"   File ID:  {re_uploaded.id}")
        same = re_uploaded.id == uploaded.id
        print(f"   Same as original: {same}")

        # --- Delete ---
        print("\n6. Deleting file...")
        client.file.delete_file(uploaded.id)
        print(f"   Deleted file: {uploaded.id}")

        # --- Verify deletion ---
        print("\n7. Verifying deletion...")
        verify = client.file.find_file(uploaded.id)
        print(f"   File exists after delete: {verify is not None}")

    print("\nDone!")


if __name__ == "__main__":
    main()
