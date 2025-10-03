from fastapi import FastAPI, File, UploadFile, HTTPException, Depends
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from rdflib import Graph
from .model import build_empty_graph
from .graph_analysis import rdf_to_enterprise_graph, compute_centralities, composite_score, topk
import os


app = FastAPI(title="Enterprise Supply KG API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


KG_PATH = os.getenv('KG_PATH', 'data/graph.ttl')




@app.get("/health")
def health():
return {"status": "ok"}




@app.get("/kg/download")
def download_kg():
if not os.path.exists(KG_PATH):
raise HTTPException(status_code=404, detail="KG not found")
return FileResponse(KG_PATH, media_type='text/turtle', filename='graph.ttl')




@app.post("/kg/upload")
async def upload_kg(file: UploadFile = File(...)):
contents = await file.read()
with open(KG_PATH, 'wb') as f:
f.write(contents)
return {"status": "uploaded"}




@app.get("/analysis/topk")
def api_topk(k: int = 10):
g = Graph()
g.parse(KG_PATH, format='turtle')
G = rdf_to_enterprise_graph(g)
centralities = compute_centralities(G)
scores = composite_score(centralities)
return {"top": topk(scores, k=k)}




@app.post("/sparql")
async def run_sparql(query: dict):
q = query.get('query')
if not q:
raise HTTPException(status_code=400, detail="query missing")
g = Graph()
g.parse(KG_PATH, format='turtle')
try:
raise HTTPException(status_code=500, detail=str(e))