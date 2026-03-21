import secrets
import time
from enum import StrEnum
from pathlib import Path

from cachetools import TTLCache
from fastapi import APIRouter, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

router = APIRouter()


class Lang(StrEnum):
    EN = "en"
    FR = "fr"
    IT = "it"
    PT = "pt"


COOKIE_EXPIRATION_TIME = 60

cookies_store = TTLCache(
    maxsize=100,
    ttl=COOKIE_EXPIRATION_TIME,
    timer=lambda: time.monotonic(),
)


@router.get("/home/{lang}", response_class=HTMLResponse)
async def home(request: Request, lang: Lang, name: str = Query(default="")):
    request_cookie = request.cookies.get("TRACKING")
    cookie_content = cookies_store.get(request_cookie, "Invalid")
    if cookie_content == "Invalid":
        # create new cookie
        response_cookie = secrets.token_hex(4)
        cookies_store[response_cookie] = response_cookie
        back = False
    else:
        back = True
        response_cookie = request_cookie
    response = templates.TemplateResponse(
        request=request, name=f"home-{lang}.j2", context={"name": name, "back": back}
    )
    response.set_cookie(key="TRACKING", value=response_cookie)
    return response
