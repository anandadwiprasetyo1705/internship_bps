from typing import Optional, Any

def standard_response(
    code: int = 200,
    message: str = "success",
    data: Optional[Any] = None
):
  return {
      "code": code,
      "message": message,
      "data": data
  }
