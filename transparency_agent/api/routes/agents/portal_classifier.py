from fastapi import APIRouter

from pydantic import BaseModel

router = APIRouter()


class ClassifierRequest(BaseModel):
    request_id: str = "1"


class ClassifierResponse(BaseModel):
    message: str = ""


@router.post("/", response_model=ClassifierResponse)
async def run(request: ClassifierRequest) -> ClassifierResponse:
    """
    Process a transparency request asynchronously
    """
    print(request)

    return ClassifierResponse(message="Request processed successfully")
