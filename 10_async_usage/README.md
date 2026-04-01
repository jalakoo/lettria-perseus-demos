# 10 - Async Usage

Demonstrates the full async interface using `async with` and `await`.

## What This Tests

- `async with PerseusClient() as client` - Async context manager
- `await client.build_graph_async()` - Async graph building
- `await client.file.upload_file_async()` - Async file upload
- `await client.file.wait_for_file_upload_async()` - Async file polling
- `await client.file.find_files_async()` - Async file search
- `await client.file.delete_file_async()` - Async file deletion
- `await client.ontology.upload_ontology_async()` - Async ontology upload
- `await client.ontology.wait_for_ontology_upload_async()` - Async ontology polling
- `await client.ontology.find_ontologies_async()` - Async ontology search
- `await client.ontology.delete_ontology_async()` - Async ontology deletion
- `await kg.save_to_neo4j_async()` - Async Neo4j push
- `await kg.save_to_falkordb_async()` - Async FalkorDB push

## Run

```bash
cd 10_async_usage
python main.py
```

## Expected Output

- All operations complete using async/await pattern
- File and ontology uploads with status polling
- Graph built and exported
- Optional Neo4j/FalkorDB pushes (gracefully skipped if not configured)
- Cleanup of uploaded resources
