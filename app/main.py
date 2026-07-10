from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

from app.api.routes.pages import router as pages_router
from app.api.routes.ai import router as ai_router
from app.api.routes.contact import router as contact_router
from app.api.routes.hire import router as hire_router

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent.parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

app.include_router(pages_router)
app.include_router(ai_router)
app.include_router(contact_router)
app.include_router(hire_router)


# ------------------------------
# Global Exception Handler
# ------------------------------
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):

    if exc.status_code == 404:
        return templates.TemplateResponse(
            request=request,
            name="404.html",
            context={
                "title": "404 | Found a bug in the Matrix",
                "message": exc.detail,
            },
            status_code=404,
        )

    return HTMLResponse(
        content=f"<h1>{exc.status_code}</h1><p>{exc.detail}</p>",
        status_code=exc.status_code,
    )


# Optional (Unexpected Server Errors)
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):

    print(exc)

    return templates.TemplateResponse(
        request=request,
        name="500.html",
        context={
            "title": "500 | Internal Server Error",
        },
        status_code=500,
    )
