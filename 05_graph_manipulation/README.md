# 05 - Graph Manipulation

Programmatically add entities and relations to a knowledge graph after extraction.

## What This Tests

- Creating `Entity` objects with typed `LiteralValue` properties
- Creating `Relation` objects with properties
- Appending entities and relations to an existing `KnowledgeGraph`
- XSD datatypes: `xsd:integer`, `xsd:string`, `xsd:boolean`
- Exporting the modified graph to TTL and CQL

## Run

```bash
cd 05_graph_manipulation
python main.py
```

## Expected Output

- Initial entity/relation counts from extraction
- Custom entities and relations added programmatically
- Modified graph saved to `output/modified_graph.ttl` and `output/modified_graph.cql`
