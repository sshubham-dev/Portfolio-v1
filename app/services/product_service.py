from fastapi import HTTPException
from pymongo import ReturnDocument
from app.db.database import products_collection
from app.schemas.product_schema import ProductSchema
from app.utils.query import search
from app.utils.logger import logger


def get_all_products(q, category, page, limit, sort_by="title", sort_order=1):
    fields = [
    "title",
    "description",
]
    result = search(products_collection, q, category, fields, page, limit, sort_by, sort_order)
    if result:
        return result
    else:
        raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


def get_product_by_slug(slug: str):
    result = products_collection.find_one_and_update({"slug": slug}, {"$inc": {"views": 1}}, return_document=ReturnDocument.AFTER)
    if result:
        logger.info(f"Product '{slug}' found. Views incremented to {result['views']}.")
        return result
    else:
        raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


def get_related_products(category: str, current_slug: str):
    print(category)
    result = list(products_collection.find({"category": category, "slug":{"$ne": current_slug}}).limit(5))
    if result:
        logger.info(f"Found {len(result)} related products for category '{category}' excluding slug '{current_slug}'.")
        return result
    else:
        raise HTTPException(
        status_code=404,
        detail="Product not found"
    )