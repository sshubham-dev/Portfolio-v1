from pydantic import BaseModel

class ProductSchema(BaseModel):
    title: str
    slug: str
    description: str
    category: str
    image_url: str
    tech: list[str]
    seo_title: str
    seo_description: str
    views: int
    comments: list[dict] = []
