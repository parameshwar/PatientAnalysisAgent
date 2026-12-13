# %%
from pydantic import BaseModel, Field, EmailStr, ValidationError, field_validator
from typing import List, Dict, Optional

# %%
class Patient(BaseModel):
    name:str = Field(..., description="The patient's full name", example="John Doe", max_length=30, min_length=5)
    age:int = Field(..., description="The patient's age",ge=0,le=120)
    gender:str = Field(..., description="The patient's gender")
    email:EmailStr = Field(..., description="The patient's email address")
    weight:float = Field(..., description="The patient's weight in kilograms", ge=0)
    married:Optional[bool] = None
    allergies:Optional[List[str]] = None
    contact_info:Optional[Dict[str,str]] = None

    @field_validator('email')
    def validate_email(cls, value):
        if '@' not in value:
            raise ValueError("Invalid email address")
        valid_domains = ['gmail.com', 'yahoo.com', 'outlook.com']
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise ValueError(f"Email domain must be one of {valid_domains}")

    @field_validator('gender')
    def validate_gender(cls, value):
        if value not in ['Male', 'Female', 'Other']:
            raise ValueError("Invalid gender")
        return value



# %%
patient_data = {"name": "John Doe", "age": 30, "gender": "Male", "email": "john.doe@gmail.com", "weight": 70.5, "married": True, "allergies": ["Peanuts", "Shellfish"], "contact_info": {"phone": "123-456-7890", "address": "123 Main St"}}
try: 
    patient = Patient(**patient_data)
    print(patient.model_dump())
    print(patient.model_dump_json(indent=4))
except ValidationError as e:
    print(f"Validation error: {e}")

# %%



