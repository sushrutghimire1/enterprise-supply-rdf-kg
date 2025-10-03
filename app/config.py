import os
from pydantic import BaseSettings




class Settings(BaseSettings):
APP_NAME: str = "Enterprise Supply KG"
DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./ent.db")
RDF_STORE: str = os.getenv("RDF_STORE", "rdflib") # or blazegraph/jena
SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret")
TOKEN_EXPIRY_MINUTES: int = 60




settings = Settings()