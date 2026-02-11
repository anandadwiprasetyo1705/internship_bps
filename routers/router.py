from fastapi import APIRouter
from routers.classes import HelloRequest
from helpers.response import standard_response

router = APIRouter()

@router.post(
    "/hello",
    summary="Greet a user",
    description="Returns a greeting message for the provided name.",
    tags=["Initiation"]
)
async def say_hello(request: HelloRequest):
    greeting = f"Hello, {request.name}!"
    return standard_response(data={"greeting": greeting})