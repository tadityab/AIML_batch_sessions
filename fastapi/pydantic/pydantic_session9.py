from pydantic import BaseModel, ValidationError, ConfigDict 


# Ignore - ConfigDict
class SimpleConfigDict(BaseModel):
    temperature: float = 0.7 

cfg = SimpleConfigDict(temperture=1.0)
print(cfg)

print("-" * 50)

# Forbid
class SimpleConfigDict1(BaseModel):
    model_config = ConfigDict(extra='forbid')
    temperature: float = 0.7 

try: 
    SimpleConfigDict1(temperture=1.0)
except ValidationError as e:
    print(e.errors()[0]['msg'])

print("-" * 50)

# allow 
class SimpleConfigDict2(BaseModel):
    model_config = ConfigDict(extra='allow')
    temperature: float = 0.7 

s = SimpleConfigDict2(temperture=1.0)
print(s)

print("-" * 50)

# Strict = True 
# Strict Mode Vs. Lax Coercion 

class StrictMode(BaseModel):
    model_config = ConfigDict(strict=True)
    age: int 
    active: bool 

try: 
    StrictMode(age="21", active=1)
except ValidationError as e:
    for err in e.errors():
        print(err["loc"], " " , err["msg"])

print("-" * 50)

# Validation with model_validate 
try: 
    SimpleConfigDict2.model_validate(
        {"temperature":"12.0"},
        strict=True 
    )
except ValidationError as e: 
    print(e.errors()[0]['msg'])


print("-" * 50)

# Validate_assignment = True 

class MutableStudent(BaseModel):
    name: str 
    age: int 

ms = MutableStudent(name="Ram", age=22)
print(ms)
ms.age = "not age"
print(ms)

print("-"*20)

class FixedStudent(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    name: str 
    age: int 

fs = FixedStudent(name="Ram", age= 21)
print(fs)
fs.age = "23"
print(fs)
try:
    fs.age = "no age"
    print(fs)
except ValidationError as e: 
    print(e.errors()[0]['msg'])

print("-" * 50)

# Fronzen 

class FronzenStudent(BaseModel):
    model_config = ConfigDict(frozen=True)
    name: str 
    age: int 

fs = FronzenStudent(name="Ram", age= 21)
print(fs)

try: 
    fs.age=30
except ValidationError as e: 
    print(e.errors()[0]['msg'])

print("-" * 50)

# Model_copy 

fs1 = fs.model_copy(update={"age":22})
print(fs1)
print(fs)

# Deep Copy 

class BagPack(BaseModel):
    tags: list[str]

b = BagPack(tags=["ai"])
print(b)

print("-"* 20)
b_deep = b.model_copy(deep=True)
b_shallow = b.model_copy()
b.tags.append("ml")
print(b_deep)
print(b)
print(b_shallow)

print("-" * 50)

# Issue : 
# if you use model_copy(update=....)
# then it skips update validation. 

# Tell me how to enable this validation. 

print("-" * 50)

# Model Convenience Flags 

class User(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True, 
        str_min_length=2,
        str_to_upper=True
    )
    username: str 
    city: str 


print(User(username=" Ram  ", city=" Mumbai  "))

###
"""
use_enum_value=True 
validate_default=True 
coerce_numbers_to_str=True
from_attributes=True 
arbitrary_types_Allowed=True

"""