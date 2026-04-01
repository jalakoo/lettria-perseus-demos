# 06 - Export Formats

Demonstrates all export formats available for knowledge graphs.

## What This Tests

- `kg.to_ttl()` / `kg.save_ttl()` - Turtle/RDF serialization
- `kg.to_cql(strip_prefixes=True)` / `kg.save_cql()` - Cypher with clean labels
- `kg.to_cql(strip_prefixes=False)` - Cypher with full URI prefixes
- `kg.to_json()` - JSON dictionary export
- `client.ttl.parse_ttl_to_knowledge_graph()` - Round-trip TTL parsing
- `kg.ttl_content` - Raw TTL from the API

## Run

```bash
cd 06_export_formats
python main.py
```

## Expected Output

- TTL, CQL (both variants), and JSON exports saved to `output/`
- Preview of each format
- Round-trip parsing verification (re-parse TTL and compare counts)
