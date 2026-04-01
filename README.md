# Perseus Client - Sample Apps

Sample applications demonstrating all key features of the [perseus-client](https://pypi.org/project/perseus-client/) Python SDK. Perseus transforms unstructured text into structured, queryable knowledge graphs.

## Table of Contents

- [Quick Start](#quick-start)
- [Sample Apps](#sample-apps)
  - [01 - Basic Graph Building](#01---basic-graph-building)
  - [02 - Graph Building with Ontology](#02---graph-building-with-ontology)
  - [03 - File Operations](#03---file-operations)
  - [04 - Ontology Operations](#04---ontology-operations)
  - [05 - Graph Manipulation](#05---graph-manipulation)
  - [06 - Export Formats](#06---export-formats)
  - [07 - Graph Interlinking](#07---graph-interlinking)
  - [08 - Neo4j Integration](#08---neo4j-integration)
  - [09 - FalkorDB Integration](#09---falkordb-integration)
  - [10 - Async Usage](#10---async-usage)
  - [11 - Metadata Injection](#11---metadata-injection)
- [Feature Coverage Matrix](#feature-coverage-matrix)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)

## Quick Start

### 1. Prerequisites

- Python 3.10+
- A Perseus API key from [perseus.lettria.net](https://perseus.lettria.net)

### 2. Install dependencies

```bash
# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# Install with all optional dependencies (Neo4j + FalkorDB)
pip install -r requirements.txt

# Or install with specific extras only:
# pip install "perseus-client[neo4j]==1.0.0rc9" python-dotenv
# pip install "perseus-client[falkordb]==1.0.0rc9" python-dotenv
```

### 3. Configure environment

All sample apps share a **single `.env` file in the project root**. You only need to create it once — each sample automatically loads it from `../.env` relative to its own directory.

```bash
cp sample.env .env
# Edit .env and add your PERSEUS_API_KEY
```

> **Note:** You do **not** need to copy `.env` into each sample directory. Every `main.py` resolves the `.env` path using `os.path.join(os.path.dirname(__file__), "..", ".env")`, so it always reads from the project root regardless of your current working directory.

### 4. Run a sample

You can run any sample from the project root or from inside the sample directory — both work:

```bash
# From the project root
python 01_basic_graph_building/main.py

# Or from inside the sample directory
cd 01_basic_graph_building
python main.py
```

## Sample Apps

### 01 - Basic Graph Building

The simplest workflow: convert a text file into a knowledge graph and inspect entities, relations, and documents.

```bash
cd 01_basic_graph_building && python main.py
```

**Features:** `PerseusClient` sync context manager, `build_graph()`, entity/relation inspection, `to_json()`

---

### 02 - Graph Building with Ontology

Use an OWL ontology to guide and constrain entity/relation extraction. Compares results with and without an ontology.

```bash
cd 02_graph_with_ontology && python main.py
```

**Features:** `build_graph(ontology_path=...)`, ontology-guided extraction, entity type analysis, namespace mappings

---

### 03 - File Operations

Low-level file management: upload, wait for processing, find, and delete files.

```bash
cd 03_file_operations && python main.py
```

**Features:** `FileService` (upload, wait, find, delete), `FileStatus` enum, content deduplication (SHA-256)

---

### 04 - Ontology Operations

Low-level ontology management: upload, wait for processing, find, and delete ontologies.

```bash
cd 04_ontology_operations && python main.py
```

**Features:** `OntologyService` (upload, wait, find, delete), `OntologyStatus` enum, content deduplication

---

### 05 - Graph Manipulation

Programmatically add entities and relations to a knowledge graph after extraction.

```bash
cd 05_graph_manipulation && python main.py
```

**Features:** `Entity`, `Relation`, `LiteralValue` models, XSD datatypes (`xsd:integer`, `xsd:string`, `xsd:boolean`), modified graph export

---

### 06 - Export Formats

Export knowledge graphs in all supported formats: TTL, CQL, and JSON.

```bash
cd 06_export_formats && python main.py
```

**Features:** `to_ttl()`/`save_ttl()`, `to_cql()`/`save_cql()` (with and without prefix stripping), `to_json()`, `TTLService.parse_ttl_to_knowledge_graph()` (round-trip parsing)

---

### 07 - Graph Interlinking

Merge multiple knowledge graphs with entity deduplication.

```bash
cd 07_graph_interlinking && python main.py
```

**Features:** Multi-file `build_graph()`, `KnowledgeGraph.interlink()`, `interlinking_key_uri`, `immutable_properties`, `merge_properties_on_conflict`

---

### 08 - Neo4j Integration

Push knowledge graphs directly to a Neo4j graph database. **Requires a running Neo4j instance.**

```bash
# Start Neo4j (Docker)
docker run -d --name neo4j -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/your_password neo4j:latest

cd 08_neo4j_integration && python main.py
```

**Features:** `kg.save_to_neo4j()`, `strip_prefixes`, `Neo4jService.execute_cql_string()`, `Neo4jService.save_output_to_neo4j()`

---

### 09 - FalkorDB Integration

Push knowledge graphs directly to a FalkorDB instance. **Requires a running FalkorDB instance.**

```bash
# Start FalkorDB (Docker)
docker run -d --name falkordb -p 6379:6379 falkordb/falkordb:latest

cd 09_falkordb_integration && python main.py
```

**Features:** `kg.save_to_falkordb()`, `FalkorDBService.execute_cql_string()`, `FalkorDBService.save_output_to_falkordb()`

---

### 10 - Async Usage

Full async interface using `async with` and `await` for all major operations.

```bash
cd 10_async_usage && python main.py
```

**Features:** Async context manager, `build_graph_async()`, async file/ontology/Neo4j/FalkorDB operations, `asyncio.run()`

---

### 11 - Metadata Injection

Add custom metadata to graphs at build time and enrich TTL/CQL outputs post-processing.

```bash
cd 11_metadata_injection && python main.py
```

**Features:** `build_graph(metadata={...})`, `TTLService.add_metadata_to_ttl()`, `CQLService.add_metadata_to_cql()`, `refresh_graph=True`

---

## Feature Coverage Matrix

| Feature | Sample(s) |
|---------|-----------|
| `PerseusClient` (sync) | 01-09, 11 |
| `PerseusClient` (async) | 10 |
| `build_graph()` | 01, 02, 05-08, 11 |
| `build_graph_async()` | 10 |
| `build_graph()` with ontology | 02, 07, 08, 09 |
| `build_graph()` with metadata | 01, 11 |
| `build_graph(refresh_graph=True)` | 11 |
| Multi-file parallel processing | 07 |
| `FileService` (upload/find/delete) | 03 |
| `OntologyService` (upload/find/delete) | 04 |
| Content deduplication | 03, 04 |
| `Entity` / `Relation` / `LiteralValue` | 05 |
| Graph manipulation (add entities) | 05 |
| `to_ttl()` / `save_ttl()` | 05, 06, 07 |
| `to_cql()` / `save_cql()` | 05, 06, 07 |
| `to_json()` | 01, 06 |
| `strip_prefixes` (True vs False) | 06, 08 |
| `TTLService.parse_ttl_to_knowledge_graph()` | 06 |
| `TTLService.add_metadata_to_ttl()` | 11 |
| `CQLService.add_metadata_to_cql()` | 11 |
| `KnowledgeGraph.interlink()` | 07 |
| `save_to_neo4j()` / `save_to_neo4j_async()` | 08, 10 |
| `Neo4jService.execute_cql_string()` | 08 |
| `Neo4jService.save_output_to_neo4j()` | 08 |
| `save_to_falkordb()` / `save_to_falkordb_async()` | 09, 10 |
| `FalkorDBService.execute_cql_string()` | 09 |
| `FalkorDBService.save_output_to_falkordb()` | 09 |
| Async file operations | 10 |
| Async ontology operations | 10 |
| Exception handling | 08, 09, 10 |
| `FileStatus` / `OntologyStatus` enums | 03, 04, 10 |

## Project Structure

```
perseus-client-pypi/
├── README.md                  # This file
├── sample.env                 # Template environment configuration
├── requirements.txt           # Python dependencies
├── .env                       # Your local config (create from sample.env)
├── 00_sources/                # Shared test data
│   ├── sample.txt             # Marie Curie biography
│   ├── person1.txt            # Albert Einstein biography
│   ├── person2.txt            # Niels Bohr biography
│   └── ontology.ttl           # OWL ontology (Person, Organization, Location, Award)
├── 01_basic_graph_building/
│   ├── main.py
│   └── README.md
├── 02_graph_with_ontology/
│   ├── main.py
│   └── README.md
├── 03_file_operations/
│   ├── main.py
│   └── README.md
├── 04_ontology_operations/
│   ├── main.py
│   └── README.md
├── 05_graph_manipulation/
│   ├── main.py
│   └── README.md
├── 06_export_formats/
│   ├── main.py
│   └── README.md
├── 07_graph_interlinking/
│   ├── main.py
│   └── README.md
├── 08_neo4j_integration/
│   ├── main.py
│   └── README.md
├── 09_falkordb_integration/
│   ├── main.py
│   └── README.md
├── 10_async_usage/
│   ├── main.py
│   └── README.md
└── 11_metadata_injection/
    ├── main.py
    └── README.md
```

## Troubleshooting

### `ConfigurationException: PERSEUS_API_KEY is required`

Make sure you've created a `.env` file from `sample.env` and set your API key:

```bash
cp sample.env .env
# Edit .env and set PERSEUS_API_KEY=your_key_here
```

### `ModuleNotFoundError: No module named 'neo4j'`

Install with the Neo4j extra:

```bash
pip install "perseus-client[neo4j]==1.0.0rc9"
```

### `ModuleNotFoundError: No module named 'falkordb'`

Install with the FalkorDB extra:

```bash
pip install "perseus-client[falkordb]==1.0.0rc9"
```

### Neo4j/FalkorDB connection errors

Make sure the database is running and the connection details in `.env` are correct. See the Docker quick-start commands in samples 08 and 09.

### `APIException: 401 Unauthorized`

Your API key is invalid or expired. Generate a new one at [perseus.lettria.net](https://perseus.lettria.net).

### `APIException: 409 Conflict`

This is expected behavior - it means the file/ontology was already uploaded (content deduplication). The client handles this automatically.
