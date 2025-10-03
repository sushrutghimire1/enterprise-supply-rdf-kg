import argparse




def ingest_enterprises_csv(path: str, g=None):
if g is None:
g = build_empty_graph()
df = pd.read_csv(path)
for _, r in df.iterrows():
add_enterprise(g, str(r['id']), r.get('name', f"Enterprise_{r['id']}"), r.get('country', 'UNK'))
return g




def ingest_relations_csv(path: str, g=None):
if g is None:
g = build_empty_graph()
df = pd.read_csv(path)
for _, r in df.iterrows():
sup = EX[f"enterprise/{int(r['supplier'])}"]
cus = EX[f"enterprise/{int(r['customer'])}"]
link_supply(g, sup, cus, volume=r.get('volume'), money=r.get('money'))
return g




def ingest_country_risks(path: str, g=None):
if g is None:
g = build_empty_graph()
df = pd.read_csv(path)
for _, r in df.iterrows():
add_country(g, r['iso3'], r.get('name', r['iso3']), political_risk=r.get('political_risk'), env_risk=r.get('env_risk'))
return g




def cli():
parser = argparse.ArgumentParser("ingest")
parser.add_argument("--enterprises")
parser.add_argument("--relations")
parser.add_argument("--countries")
parser.add_argument("--out", default="data/graph.ttl")
args = parser.parse_args()
g = build_empty_graph()
if args.enterprises:
ingest_enterprises_csv(args.enterprises, g)
if args.relations:
ingest_relations_csv(args.relations, g)
if args.countries:
ingest_country_risks(args.countries, g)
g.serialize(destination=args.out, format='turtle')
print(f"Exported RDF => {args.out}")




if __name__ == '__main__':
cli()