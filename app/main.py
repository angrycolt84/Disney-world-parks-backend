import json

import requests
from fastapi import FastAPI, Request
from fastapi.datastructures import URL
from fastapi.responses import RedirectResponse

from app.home import Lang
from app.home import router as home_router
from app.models import Entity

app = FastAPI(title="Disney Portal", description="Disney Parks Portal")


app.include_router(home_router)


@app.get("/", response_class=RedirectResponse)
async def root():
    return RedirectResponse(url="home/en")


@app.get("/home")
async def home_default(request: Request):
    return RedirectResponse(url=URL(path="/home/en", query=request.url.query))


@app.get("/{lang}", response_class=RedirectResponse)
async def root_language(request: Request, lang: Lang = "en"):
    return RedirectResponse(url=URL(path=f"/home/{lang}", query=request.url.query))


@app.get("/entities/")
async def get_entities(response_model=Entity):
    fields = ["id", "entityType", "name"]
    res = requests.get(
        url="https://api.themeparks.wiki/v1/entity/e957da41-3552-4cf6-b636-5babc5cbc4e5/children"
    )
    output_dict = json.loads(res.content)
    children = [
        {k: v for k, v in item.items() if k in fields}
        for item in output_dict["children"]
    ]
    return children
