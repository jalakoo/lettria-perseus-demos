# 04 - Ontology Operations

Demonstrates low-level ontology management using the `OntologyService`.

## What This Tests

- `client.ontology.upload_ontology()` - Upload a TTL ontology file
- `client.ontology.wait_for_ontology_upload()` - Poll until processing completes
- `client.ontology.find_ontology()` - Find a single ontology by ID
- `client.ontology.find_ontologies()` - Find multiple ontologies by ID list
- `OntologyStatus` enum values (PENDING, UPLOADED, FAILED)
- Content deduplication (re-uploading the same ontology returns existing record)
- `client.ontology.delete_ontology()` - Delete an ontology

## Run

```bash
cd 04_ontology_operations
python main.py
```

## Expected Output

- Ontology upload with ID and status
- Status transitions from PENDING to UPLOADED
- Successful find operations
- Deduplication detection on re-upload
- Successful deletion and verification
