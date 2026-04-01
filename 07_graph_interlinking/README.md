# 07 - Graph Interlinking

Demonstrates merging multiple knowledge graphs with entity deduplication.

## What This Tests

- `build_graph()` with multiple file paths (parallel processing)
- `KnowledgeGraph.interlink()` static method for graph merging
- `interlinking_key_uri` - The RDF property used to match entities (default: `rdfs:label`)
- `immutable_properties` - Properties that must not conflict for a merge
- `merge_properties_on_conflict` - Whether to merge conflicting values into lists
- Entity deduplication across separate graphs (e.g., "Albert Einstein" appears in both files)

## Run

```bash
cd 07_graph_interlinking
python main.py
```

## Expected Output

- Two separate graphs built from `person1.txt` (Einstein) and `person2.txt` (Bohr)
- Shared entities (like "Nobel Prize", "United States") deduplicated after interlinking
- Merged graph with fewer total entities than the sum of individual graphs
- Merged graph saved to `output/`
