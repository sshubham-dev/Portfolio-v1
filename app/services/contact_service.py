from app.db.database import contact_collection
from app.schemas.contact_schema import ContactSchema

def create_contact(data: ContactSchema):
    print(data)
    new_contact = contact_collection.insert_one(data)
    if not new_contact:
        return "Error Creating Contact"
    print(type(new_contact))
    return {
        "success": True,
        "message": "Contact Created Successfully",
    }