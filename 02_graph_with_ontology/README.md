# 02 - Graph Building with Ontology

Demonstrates ontology-guided extraction. An OWL ontology constrains which entity types and relation predicates Perseus extracts.

## What This Tests

- `build_graph()` with `ontology_path` parameter
- Comparing extraction results with and without an ontology
- Inspecting entity types and relation predicates
- Namespace mappings from the ontology

## Run

```bash
cd 02_graph_with_ontology
python main.py
```

## Expected Output

- Side-by-side comparison of entity/relation counts with and without ontology
- Entity type breakdown (Person, Location, Organization, etc.)
- Relation predicate breakdown (bornIn, workedAt, wonAward, etc.)
