# 01 - Basic Graph Building

The simplest Perseus workflow: convert a text file into a knowledge graph and inspect the results.

## What This Tests

- `PerseusClient` initialization with sync context manager (`with`)
- `build_graph()` with a single text file
- Inspecting `KnowledgeGraph` entities, relations, and documents
- `to_json()` export

## Source Files

| File | Description |
|------|-------------|
| `main.py` | Sample script that builds a graph and prints the results |
| `../00_sources/sample.txt` | Input text file used by this sample |

## Run

```bash
cd 01_basic_graph_building
python main.py
```

## Expected Output

Console output only — this sample prints the graph contents to the terminal but does **not** save any local files or push to a database. The generated knowledge graph is stored on the Perseus API and can be viewed in the [Perseus dashboard](https://perseus.lettria.net).

You should see:

- A list of extracted entities (people, places, organizations) with their types
- Relations between those entities (e.g., `MarieCurie --[bornIn]--> Warsaw`)
- Document metadata (ID and content preview)
- A JSON preview of the graph structure via `to_json()`

> **Next steps:** To save the graph locally, see [06 - Export Formats](../06_export_formats/). To push to a graph database, see [08 - Neo4j](../08_neo4j_integration/) or [09 - FalkorDB](../09_falkordb_integration/).
