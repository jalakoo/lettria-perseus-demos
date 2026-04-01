# 11 - Metadata Injection

Demonstrates adding custom metadata to graphs at build time and post-processing.

## What This Tests

- `build_graph(metadata={...})` - Inject metadata during graph construction
- `client.ttl.add_metadata_to_ttl()` - Add metadata to TTL content post-processing
- `client.cql.add_metadata_to_cql()` - Add metadata to CQL content post-processing
- `build_graph(refresh_graph=True)` - Force reprocessing even if cached results exist
- Metadata propagation to all nodes and relationships

## Run

```bash
cd 11_metadata_injection
python main.py
```

## Expected Output

- Graph built with custom metadata (source_file, pipeline_version, etc.)
- TTL and CQL outputs enriched with additional metadata post-build
- Enriched files saved to `output/`
- Refreshed graph demonstrating `refresh_graph=True`
