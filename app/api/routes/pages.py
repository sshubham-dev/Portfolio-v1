from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from pathlib import Path
from app.services.product_service import get_all_products, get_product_by_slug, get_related_products
from app.services.blog_service import get_all_blogs, get_blog_by_slug, get_related_blogs
from app.utils.logger import logger

router = APIRouter()
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

@router.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "name": "Shubham Kumar",
            "title": "Shubham Kumar's Portfolio",
            "current_page": "home",
        }
    )


@router.get("/about")
async def about(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={
            "title": "About Shubham Kumar",
            "skills": [ "Python", "FastAPI", "JavaScript", "Node.js", "MongoDB",],
            "current_page": "about"
        }
    )


@router.get("/products")
async def products(request: Request, q: str = "", category: str = "", limit: int = 10, page: int = 1, sort_by: str = "title", sort_order: int = 1):
    logger.info(
        f"GET /products | q={q} | page={page} | limit={limit}"
    )
    all_products = get_all_products(q, category, page, limit, sort_by, sort_order)
    return templates.TemplateResponse(
        request=request,
        name="products.html",
        context={
            "title": "Real World Products by Shubham Kumar",
            "products": all_products,
            "current_page": "products"
        }
    )


@router.get("/product/{slug}")
async def product_detail(request: Request, slug: str):
    
    product = get_product_by_slug(slug)
    related_products = get_related_products(product["category"], slug) if product else []
    return templates.TemplateResponse(
        request= request,
        name="product_detail.html",
        context={
            "title": slug,
            "current_page": "products",
            "product": product,
            "related_products": related_products,
        }
    )


@router.get("/blogs")
async def blogs(request: Request, q: str = "", category: str = "", limit: int = 10, page: int = 1, sort_by: str = "title", sort_order: int = 1):
    logger.info(
        f"GET /blogs | q={q} | page={page} | limit={limit}"
    )
    all_blogs = get_all_blogs(q, category, page, limit, sort_by, sort_order)
    return templates.TemplateResponse(
        request=request,
        name="blog.html",
        context={
            "title": "Experience of Shubham Kumar",
            "current_page": "blogs",
            "blogs": all_blogs
        }
    )


@router.get("/blog/{slug}")
async def blog(request: Request, slug: str):
    blog_by_slug = get_blog_by_slug(slug)
    related_blogs = get_related_blogs(blog_by_slug["category"], slug) if blog_by_slug else []
    return templates.TemplateResponse(
        request=request,
        name="blog_detail.html",
        context={
            "title": slug,
            "current_page":"blogs",
            "blog": blog_by_slug,
            "related_blogs": related_blogs
        }
    )


@router.get("/contact")
async def contact(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={
            "title": "Contact Shubham Kumar",
            "current_page": "contact"
        }
    )


@router.get("/hire-me")
async def hire_me(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="hire.html",
        context={
            "title": "Hire Shubham Kumar",
            "current_page": "hire-me"
        }
    )


@router.get("/health")
async def get_health(request: Request):
    return {
    "status": "healthy",
    "service": "Portfolio API",
    "version": "1.0.0"
}