from fastapi import FastAPI
from exceptions import (pincode_not_found_exception_handler,
                         invalid_pincode_exception_handler,
                           pincodeNotFoundException,
                             InvalidPincodeException)
from models import PincodeRequest, LocationResponse, BulkPincodeRequest, BulkLocationResponse
from data import pincode_db
app = FastAPI(
title="Pincode API",
description="This is a simple API to get the details of a pincode.",)

#register your custom exception handlers
app.add_exception_handler(pincodeNotFoundException, pincode_not_found_exception_handler)
app.add_exception_handler(InvalidPincodeException, invalid_pincode_exception_handler)

@app.get("/")
def root():
    return{"message": "Welcome to the Pincode API."}

@app.get("/pincode/{pincode}", response_model=LocationResponse)
def get_location(pincode: str):
    #validate pincode format
    if not pincode.isdigit() or len(pincode) != 6:
        raise InvalidPincodeException(pincode)
    
    #check if pincode exists in the database
    if pincode not in pincode_db:
        raise pincodeNotFoundException(pincode)
    
    return pincode_db[pincode]

@app.post("/pincodes/bulk", response_model=BulkLocationResponse)
def post_bulk_location(request: BulkPincodeRequest):
    found = 0
    not_found = 0
    results = []
    missing = []
    
    for pincode in request.pincodes:
        #validate pincode format
        if not pincode.isdigit() or len(pincode) != 6:
            raise InvalidPincodeException(pincode)
        
        #check if pincode exists in the database
        if pincode in pincode_db:
            found += 1
            results.append(pincode_db[pincode])
        else:
            not_found += 1
            missing.append(pincode)
    
    return BulkLocationResponse(found=found, not_found=not_found, results=results, missing=missing)