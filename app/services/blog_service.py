from fastapi import HTTPException
from pymongo import ReturnDocument
from app.db.database import blogs_collection
from app.utils.query import search
from app.utils.logger import logger


def get_all_blogs(q, category, page, limit, sort_by="title", sort_order=1):
    fields = [
    "title",
    "description",
]
    response = search(blogs_collection, q, category, fields, page, limit, sort_by, sort_order)
    if response:
        return response
    else: 
        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )


def get_blog_by_slug(slug: str):
    response = blogs_collection.find_one_and_update(
        {"slug": slug}, 
        {"$inc": {"views": 1}}, 
        return_document=ReturnDocument.AFTER
        )
    if response:
        logger.info(f"Blog '{slug}' found. Views incremented to {response['views']}.")
        return response
    else: 
        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )


def get_related_blogs(category: str, current_slug: str):
    logger.info(f"Fetching related blogs for category '{category}' excluding slug '{current_slug}'.")
    result = list(blogs_collection.find({"category": category, "slug": {"$ne": current_slug}})).limit(5)
    if result:
        logger.info(f"Found {len(result)} related blogs for category '{category}' excluding slug '{current_slug}'.")
        return result
    else: 
        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )


def update_blog_status(slug: str, status: str):
    response = blogs_collection.update_one({"slug": slug}, {"$set": {"status": status}}, upsert=False)
    logger.info(f"Updated blog '{slug}' status to '{status}'. Modified count: {response.modified_count}.")
    return response


def delete_blog(slug: str):
    response = blogs_collection.delete_one({"slug": slug})
    logger.info(f"Deleted blog '{slug}'. Deleted count: {response.deleted_count}.")
    return response