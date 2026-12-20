"""
# Custom Validators 

1. Input Gate - check & clean messy or wrong data coming in 
2. Output formatter - format clean data going out 


5 stage in lifecycle 

1. @model_validator(mode='before')
2. @field_validator(mode = 'before') "$45.50"  45.50
3. Core Type & Field(...) 
4. @field_validator(mode='after') 
5. @model_validator(mode='after') 
"""
from pydantic import BaseModel, field_validator, ValidationError
from typing import Any

print("-" * 50)
# 1. @field_validator(mode='before')

class SimpleStudent(BaseModel):
    name: str 

    @field_validator("name")
    @classmethod 
    def clean_name(cls, v: str) -> str:
        v = v.strip().title()
        if not v:
            raise ValueError("NAme can not be empty")
        return v

s = SimpleStudent(name=" ram patil ")
print(s)

# Invalid 

try: 
    SimpleStudent(name=" ")
except ValidationError as e:
    print(e.errors()[0]["msg"])

print("-" * 50)
# Multi-field Validator 

class CompanyData(BaseModel):
    name: str 
    email: str 

    @field_validator("name")
    @classmethod 
    def clean_name(cls, v: str) -> str:
        v = v.strip().title()
        if not v:
            raise ValueError("NAme can not be empty")
        return v

    @field_validator("email")
    @classmethod
    def check_company_domain(cls, v: str) -> str: 
        v = v.strip().lower()
        if not v.endswith("company.com"):
            raise ValueError("Must have company.com domain")
        return v 

c=CompanyData(name="  Ram Patil ", email="abc@company.com")
print(c)

# InValid Scenario 
try: 
    CompanyData(name=" ram", email="abc@gmail.com")
except ValidationError as e:
    print(e.errors()[0]["msg"])


print("-" * 50)
# Forgot about return v

class CompanyData(BaseModel):
    name: str
    email: str 

    @field_validator("name")
    @classmethod 
    def clean_name(cls, v: str) -> str:
        v = v.strip().title()
        if not v:
            raise ValueError("NAme can not be empty")

c=CompanyData(name="  Ram Patil ", email="abc@company.com")
print(c)

print("-" * 50)

"""
mode = "before"  
mode = "after"
mode = "wrap" 
"""

print("-" * 50)
# price = "$1,455.50"
class Item(BaseModel):
    price: float 

    @field_validator("price", mode = "before")
    @classmethod 
    def format_price(cls, v: Any) -> Any: 
        if isinstance(v, str):
            v = v.replace("$","").replace(",","").strip()
        return v 

p = Item(price="$1,455.50")
print(p)

print("-" * 50)
#mode = "wrap"

class SafeStudent(BaseModel):
    age: int

    @field_validator("age", mode="wrap")
    @classmethod
    def safe_age(cls, v: Any, handler) -> int:
        print("  1. BEFORE handler:", repr(v))
        try:
            result = handler(v)
        except ValidationError:
            print("  -> Handler failed! Using fallback 18.")
            return 18
        print("  2. AFTER handler:", result)
        return result

s = SafeStudent(age='21')
print(s)
print("-" * 50)
s1 = SafeStudent(age='unknown')
print(s1)

print("-" * 50)
