from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, XSD


EX = Namespace("http://example.org/entkg/")
SCHEMA = Namespace("http://schema.org/")




def build_empty_graph():
g = Graph()
g.bind("ex", EX)
g.bind("schema", SCHEMA)
g.bind("rdfs", RDFS)
return g




def add_enterprise(g: Graph, eid: str, name: str, country_code: str):
ent = EX[f"enterprise/{eid}"]
g.add((ent, RDF.type, EX.Enterprise))
g.add((ent, SCHEMA.name, Literal(name)))
g.add((ent, EX.locatedIn, EX[f"country/{country_code}"]))
return ent




def add_country(g: Graph, iso3: str, name: str, political_risk: float = None, env_risk: float = None):
c = EX[f"country/{iso3}"]
g.add((c, RDF.type, EX.Country))
g.add((c, SCHEMA.name, Literal(name)))
if political_risk is not None:
g.add((c, EX.politicalRiskIndex, Literal(political_risk, datatype=XSD.decimal)))
if env_risk is not None:
g.add((c, EX.environmentalRiskIndex, Literal(env_risk, datatype=XSD.decimal)))
return c




def link_supply(g: Graph, supplier_uri: URIRef, customer_uri: URIRef, volume: float = None, money: float = None):
g.add((supplier_uri, EX.suppliesTo, customer_uri))
if volume is not None:
g.add((supplier_uri, EX.supplyVolume, Literal(volume)))
if money is not None:
g.add((supplier_uri, EX.supplyValueEUR, Literal(money)))