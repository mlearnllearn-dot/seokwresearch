from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from keyword_service import get_keywords
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()           
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"] ,
allow_headers=["*"]
)


@app.get("/api/keywords")
def keyword_research(query: str):
	return get_keywords(query)