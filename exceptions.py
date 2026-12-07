from fastapi.responses import JSONResponse
from fastapi import requests

class pincodeNotFoundException(Exception):
    def __init__(self, pincode: str):
        self.pincode = pincode

class InvalidPincodeException(Exception):
    def __init__(self, pincode: str,reason: str="Invalid pincode format"):
        self.pincode = pincode
        self.reason = reason

#custom handler

async def pincode_not_found_exception_handler(request: requests.Request, exc: pincodeNotFoundException):
    return JSONResponse(
        status_code=404,
        content={"message": f"Pincode {exc.pincode} not found."},
    )

async def invalid_pincode_exception_handler(request: requests.Request, exc: InvalidPincodeException):
    return JSONResponse(
        status_code=400,
        content={"message": f"{exc.reason}: {exc.pincode}"},
    )