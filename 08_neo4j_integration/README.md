# 08 - Neo4j Integration

Demonstrates pushing knowledge graphs directly to a Neo4j graph database.

## Prerequisites

- A running Neo4j instance (local Docker or Neo4j Aura)
- Environment variables set in `.env`:
  ```
  NEO4J_URI=bolt://localhost:7687
  NEO4J_USER=neo4j
  NEO4J_PASSWORD=your_password
  ```

### Quick Neo4j Setup (Docker)

```bash
docker run -d --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/your_password \
  neo4j:latest
```

## What This Tests

- `kg.save_to_neo4j(strip_prefixes=True)` - Push graph with clean labels
- `client.neo4j.execute_cql_string()` - Execute raw Cypher queries
- `client.neo4j.save_output_to_neo4j()` - Load a CQL file into Neo4j
- `strip_prefixes` parameter comparison

## Run

```bash
pip install "perseus-client[neo4j]==1.0.0rc9"
cd 08_neo4j_integration
python main.py
```

## Expected Output

- Graph pushed to Neo4j
- Raw Cypher query results showing node label counts
- CQL file export and re-import into Neo4j
