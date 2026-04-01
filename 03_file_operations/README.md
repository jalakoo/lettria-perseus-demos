# 03 - File Operations

Demonstrates low-level file management using the `FileService`.

## What This Tests

- `client.file.upload_file()` - Upload a text file
- `client.file.wait_for_file_upload()` - Poll until processing completes
- `client.file.find_file()` - Find a single file by ID
- `client.file.find_files()` - Find multiple files by ID list
- `FileStatus` enum values (PENDING, UPLOADED, FAILED)
- Content deduplication (re-uploading the same file returns existing record)
- `client.file.delete_file()` - Delete a file

## Run

```bash
cd 03_file_operations
python main.py
```

## Expected Output

- File upload with ID and status
- Status transitions from PENDING to UPLOADED
- Successful find operations
- Deduplication detection on re-upload
- Successful deletion and verification
