from fastapi import APIRouter, Form
from app.services.hire_service import create_hire

router = APIRouter()

@router.post("/hire")
async def post_hire(
    name: str = Form(),
    email: str = Form(),
    phoneNo: str = Form(),
    project_type: str = Form(),
    message: str = Form(),
):
    data = {
        "name": name,
        "email": email,
        "phoneNo": phoneNo,
        "project_type": project_type,
        "message": message
    }
    response = create_hire(data)
    if response:
        print("Hire created successful: ", response)
        return response