# 09 - FalkorDB Integration

Demonstrates pushing knowledge graphs directly to a FalkorDB graph database.

## Prerequisites

- A running FalkorDB instance (local Docker)
- Environment variables set in `.env`:
  ```
  FALKORDB_HOST=localhost
  FALKORDB_PORT=6379
  FALKORDB_USERNAME=
  FALKORDB_PASSWORD=
  FALKORDB_GRAPH_NAME=perseus_graph
  ```

### Quick FalkorDB Setup (Docker)

```bash
docker run -d --name falkordb \
  -p 6379:6379 \
  falkordb/falkordb:latest
```

## What This Tests

- `kg.save_to_falkordb()` - Push graph to FalkorDB
- `client.falkordb.execute_cql_string()` - Execute raw Cypher queries
- `client.falkordb.save_output_to_falkordb()` - Load a CQL file into FalkorDB

## Run

```bash
pip install "perseus-client[falkordb]==1.0.0rc9"
cd 09_falkordb_integration
python main.py
```

## Expected Output

- Graph pushed to FalkorDB
- Raw Cypher query results showing node label counts
- CQL file export and re-import into FalkorDB
