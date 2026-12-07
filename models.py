from pydantic import BaseModel,field_validator
class PincodeRequest(BaseModel):
    pincode: str

    #pincode must be a 6-digit number
    @field_validator('pincode')
    @classmethod
    def validate_pincode(cls, value):
        if not value.isdigit() or len(value) != 6:
            raise ValueError('Pincode must be a 6-digit number.')
        return value

class LocationResponse(BaseModel):
    city: str
    state: str
    country: str

class BulkPincodeRequest(BaseModel):
    pincodes: list[str]

    #pincodes must be a list of 6-digit numbers
    @field_validator('pincodes')
    @classmethod
    def validate_pincodes(cls, value):
        for pincode in value:
            if not pincode.isdigit() or len(pincode) != 6:
                raise ValueError('All pincodes must be 6-digit numbers.')
        return value

class BulkLocationResponse(BaseModel):
    status: str="success"
    found: int
    not_found: int
    results: list[LocationResponse]   
    missing: list[str]
