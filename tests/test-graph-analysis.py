import pytest
from rdflib import Graph
from app.model import build_empty_graph, add_country, add_enterprise, link_supply
from app.graph_analysis import rdf_to_enterprise_graph, compute_centralities, composite_score




def make_test_graph():
g = build_empty_graph()
add_country(g, 'DE', 'Germany', political_risk=85)
add_country(g, 'IN', 'India', political_risk=55)
e1 = add_enterprise(g, '1', 'Alpha', 'DE')
e2 = add_enterprise(g, '2', 'Beta', 'IN')
link_supply(g, e1, e2, volume=1000)
return g




def test_rdf_to_graph_and_scores():
g = make_test_graph()
G = rdf_to_enterprise_graph(g)
centralities = compute_centralities(G)
scores = composite_score(centralities)
assert isinstance(scores, dict)
assert len(scores) >= 1