from pydantic import BaseModel

class BlogSchema(BaseModel):
    title: str
    slug: str
    description: str
    category: str
    image_url: str
    seo_title: str
    seo_description: str
    views: int