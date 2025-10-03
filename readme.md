# Enterprise Supply Network Knowledge Graph


A scaffold for modeling, analyzing, and serving an RDF-based
knowledge graph of enterprise supply networks and country risk indices.


This repo demonstrates a full-stack, enterprise-level approach:


- Ingest CSV/JSON/REST data
- Normalize and map to an internal ontology (RDF/OWL)
- Store and query RDF (rdflib + optional Blazegraph/GraphDB/Apache Jena)
- Run network-analytic pipelines using NetworkX on derived graphs
- Expose an analysis & query API (FastAPI) with caching + auth
- CI, tests, Dockerfile, and example notebooks


> NOTE: This scaffold is intentionally comprehensive and contains modules,
> CLI tools, and deployment assets. Adapt files into separate modules when
> creating the repo.