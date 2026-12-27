###
"""
use_enum_value=True 
validate_default=True 
coerce_numbers_to_str=True
from_attributes=True 
arbitrary_types_Allowed=True

"""

from typing import Literal, Annotated
from dataclasses import dataclass
from pydantic import BaseModel, ValidationError, ConfigDict, Field, field_serializer, computed_field, AliasChoices
from enum import Enum
import numpy as np

class Role(Enum):
    USER= "user"
    ADMIN= "admin"

class UserClass(BaseModel):
    model_config = ConfigDict(use_enum_values=True, validate_default=True)
    role: Role = Role.USER

uc = UserClass()
print(uc)
print(uc.model_dump())

####
print("-" * 50)
# validate_default 

class Student(BaseModel):
    model_config = ConfigDict(validate_default=True)
    batch_size: int = Field(default=-5, ge=0)

try: 
    Student()
except ValidationError as e: 
    print(e.errors()[0]['msg'])

print("-" * 50)

# coerce_numbers_to_str

class ReadExcel(BaseModel):
    model_config = ConfigDict(coerce_numbers_to_str=True)
    pin_code: str 

print(ReadExcel(pin_code=123456))

print("-" * 50)
# from_attributes

@dataclass
class Student:
    name: str 
    gpa: float 

class StudentModel(BaseModel):
    name: str 
    gpa: float 

raw_student = Student(name="Ram",gpa=3.9)

try: 
    StudentModel.model_validate(raw_student)
except ValidationError as e: 
    print(e.errors()[0]['msg'])

class StudentModel1(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str
    gpa: float 

print(
    StudentModel1.model_validate(raw_student)
)

print("-" * 50)

# arbitrary_types_allowed

try: 
    class Test(BaseModel):
        em: np.ndarray
except Exception as e: 
    print(e)

print("-" * 20)

class ArrayModel(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    eid: str 
    em: np.ndarray

    @field_serializer("em", when_used="json")
    def val_ser(self, v: np.ndarray) -> list[int]:
        return v.tolist()


am = ArrayModel(eid="1",em=np.array([1,2,3]))
print(am)

print(am.model_dump_json())

print("-" * 50)

# Computed_field 

# before 
class AreaCal(BaseModel):
    width: float 
    ratio: float 

    @property
    def area(self) ->float:
        return self.width * self.ratio 


pr = AreaCal(width = 5, ratio = 5)
print(pr.area)

print(pr.model_dump())


# After 
class AreaCalc(BaseModel):
    width: float 
    ratio: float 

    @computed_field
    @property
    def area(self) ->float:
        return self.width * self.ratio 


pr = AreaCalc(width = 5, ratio = 5)
print(pr.area)

print(pr.model_dump())

print(pr.model_dump(exclude_computed_fields=True))

# Assignment - check wether we will be able to change computed field value  
# try cached_property 


print("-" * 50)

# Field Alias 

class AliasStudent(BaseModel):
    first_name: str = Field(alias="firstName")

u = AliasStudent.model_validate({"firstName":"Ram"})
print(u)
print(u.model_dump())
print(u.model_dump(by_alias=True))


try: 
    AliasStudent(first_name="Ram")
except ValidationError as e:
    print(e.errors()[0]['msg'])

# Accept both attribute 

class AliasStudent1(BaseModel):
    model_config = ConfigDict(validate_by_name=True, 
    validate_by_alias=True)
    first_name: str = Field(alias="firstName")

print(AliasStudent1(first_name="Ram"))
print(AliasStudent1(firstName="Ram"))

print("-" * 50)

# Aliaschoice 

class AliasChoiceOrder(BaseModel):
    user_id: str = Field(
        validation_alias=AliasChoices("user_id","uid","userId")
    )


print(AliasChoiceOrder.model_validate({"user_id":"ram"}))
print(AliasChoiceOrder.model_validate({"uid":"ram"}))
print(AliasChoiceOrder.model_validate({"userId":"ram"}))

print("-" * 50)
# Aliaspath - Try yourself 

# BEfore 

class UPIPayment(BaseModel):
    method: Literal['upi']
    upi_id: str 

class CardPayment(BaseModel):
    method: Literal['card']
    card_number4: str 

class Order(BaseModel):
    item: str 
    payment: UPIPayment | CardPayment

try:
    Order(item="Laptop", payment={"method":"upi"})
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], " ", err['msg'])

# after 
print("-" * 20)

Payment = Annotated[UPIPayment| CardPayment, Field(discriminator="method")]

class SmartOrder(BaseModel):
    item: str 
    payment: Payment


try:
    SmartOrder(item="Laptop", payment={"method":"upi"})
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], " ", err['msg'])

print(
    SmartOrder(item="Laptop", payment={"method":"upi","upi_id":"ram@okaxis"})
)

