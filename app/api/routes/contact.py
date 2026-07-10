from fastapi import APIRouter, Form
from app.services.contact_service import create_contact
from app.utils.logger import logger

router = APIRouter()

@router.post("/contact")
async def post_contact(
    name: str = Form(),
    email: str = Form(),
    phoneNo: str = Form(),
    project_type: str = Form(),
    message: str = Form(),
):
    logger.info(
        f"New contact request from {email}"
    )
    data = {
        "name": name,
        "email": email,
        "phoneNo": phoneNo,
        "project_type": project_type,
        "message": message,
    }
    contact_response = create_contact(data)
    if contact_response:
        print("Contact created sucessful: ", contact_response)
        return contact_response
    else:
        logger.exception(
    "Failed to create contact"
)