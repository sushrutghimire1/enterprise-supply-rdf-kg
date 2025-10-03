from rdflib import Graph
volume = float(vol)
G.add_edge(s_id, o_id, weight=volume if volume is not None else 1.0)
return G




def compute_centralities(G: nx.DiGraph):
centralities = {}
# degree (weighted)
in_deg = dict(G.in_degree(weight='weight'))
out_deg = dict(G.out_degree(weight='weight'))
centralities['in_degree'] = in_deg
centralities['out_degree'] = out_deg
# eigenvector (use undirected view)
try:
centralities['eigenvector'] = nx.eigenvector_centrality_numpy(G.to_undirected(), weight='weight')
except Exception:
centralities['eigenvector'] = {n: 0.0 for n in G.nodes}
# pagerank
centralities['pagerank'] = nx.pagerank(G, weight='weight')
# betweenness (approx if large)
centralities['betweenness'] = nx.betweenness_centrality(G, weight='weight', normalized=True)
return centralities




def composite_score(centralities, weights=None):
# normalize each centrality map to 0-1 then weighted sum
keys = list(centralities.keys())
weights = weights or {k: 1.0 for k in keys}
scores = {}
# build node set
nodes = set()
for k in keys:
nodes |= set(centralities[k].keys())
for n in nodes:
total = 0.0
denom = 0.0
for k in keys:
vals = centralities[k]
v = vals.get(n, 0.0)
# normalise per metric by max
maxv = max(vals.values()) if len(vals) > 0 else 1.0
nv = (v / maxv) if maxv > 0 else 0.0
w = weights.get(k, 1.0)
total += w * nv
denom += w
scores[n] = total / denom if denom > 0 else 0.0
return scores




def topk(scores: dict, k=10):
return sorted(scores.items(), key=lambda x: x[1], reverse=True)[:k]