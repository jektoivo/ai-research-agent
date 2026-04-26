import requests

URL = "https://api.semanticscholar.org/graph/v1/paper/search"

def fetch_papers(query, limit=5):
    params = {
        "query": query,
        "limit": limit,
        "fields": "title,abstract,url,year"
    }

    res = requests.get(URL, params=params)
    data = res.json()

    papers = []

    for p in data.get("data", []):
        if p.get("abstract") and p.get("year", 0) >= 2020:
            papers.append(p)
return papers
