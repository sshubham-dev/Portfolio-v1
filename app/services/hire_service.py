from app.db.database import hire_collection
from app.schemas.hire_schema import HireSchema

def create_hire(data: HireSchema):
    print(data)
    new_hire = hire_collection.insert_one(data)
    if not new_hire:
        return "Error Creating Hire"
    print(type(new_hire))
    return {
        "success": True,
        "message": "New Hire Created Successfully",
    }