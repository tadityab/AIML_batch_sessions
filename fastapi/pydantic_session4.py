# Literal 

from typing import Literal 
from pydantic import BaseModel, ValidationError 

class Student(BaseModel):
    name: str 
    mode: Literal["online","offline"]

s1 = Student(name="Ram",mode="online")
print(s1)

try:
    Student(name="Ram",mode="Xyz")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"* 50)

from enum import StrEnum
from pydantic import BaseModel, ValidationError 

class FeeStatus(StrEnum):
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"

class StudentBWT(BaseModel):
    name: str 
    status: FeeStatus

f1 = StudentBWT(name="Ram", status = FeeStatus.PAID)
print(f1)

f1 = StudentBWT(name="Ram", status = "pending")
print(f1)

print(f1.status.value)

# Invalid scenario
try:
    StudentBWT(name="Ram",status="Xyz")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])


print("-"*50)

## UUID Validation 

from pydantic import BaseModel, ValidationError 
from uuid import UUID 

class User(BaseModel):
    id: UUID 
    name: str 

u = User(id="d15782d9-3d8f-4624-a88b-c8e836569df8", name="Ram")
print(u)

# Invalid scenario
try:
    User(name="Ram",id="Xyz")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50)
## DAte validation

from pydantic import BaseModel, ValidationError , PastDate
from datetime import date 

class Person(BaseModel):
    name: str 
    dob: PastDate  # FutureDate

p = Person(name="Ram", dob="2000-10-20")
print(p)

# Invalid scenario
try:
    Person(name="Ram", dob="2100-10-20")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50)
## AwareDatetime validation

from pydantic import BaseModel, ValidationError , AwareDatetime 

class LoginEvent(BaseModel):
    user: str 
    login_time: AwareDatetime 

# valid 
l = LoginEvent(user="Ram", 
login_time="2026-11-12T18:00:00+05:30")
print(l)

l = LoginEvent(user="Ram", 
login_time="2026-11-12T18:00:00Z")
print(l)

# Invalid scenario
try:
    LoginEvent(user="Ram", 
login_time="2026-11-12T18:00:00")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50)

# secretStr 

from pydantic import BaseModel, ValidationError , SecretStr

class AppLogin(BaseModel):
    username: str 
    password: SecretStr 

login = AppLogin(username="bwtuser", password="my_password")
print(login)

print("-"*20)
print(login.model_dump())
print("-"*20)

print(login.password.get_secret_value())

print("-"*50)

# HttpUrl 
from pydantic import BaseModel, ValidationError , HttpUrl

class Website(BaseModel):
    name: str 
    url: HttpUrl

w = Website(name="google", url="https://www.google.com")
print(w)
 
# Invalid scenario
try:
    Website(name="google", url="asldfjlaskjf")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

# Invalid scenario
try:
    w = Website(name="google1", url="www.google.com")
    print(w)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

# Invalid scenario
try:
    w = Website(name="googl2", url="google.com")
    print(w)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

# Invalid scenario
try:
    w = Website(name="google3", url="http://www.google.com")
    print(w)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])


print("-"*50)

# EmailStr 
from pydantic import BaseModel, ValidationError , EmailStr

class Contact(BaseModel):
    name: str 
    email: EmailStr 

w = Contact(name="Ram", email="ram@gmail.com")
print(w)

# Invalid scenario
try:
    Contact(name="Ram", email="r.com")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50)

# EmailStr 
from pydantic import BaseModel, ValidationError , FilePath

class DataLoader(BaseModel):
    file: FilePath 

l = DataLoader(file=r"D:\BWT2026\AIML_batch_sessions\fastapi\pydantic_session4.py")
print(l)

# Try yourself invalid scenario 

print("-"*50)

# ByteSize 
from pydantic import BaseModel, ValidationError , ByteSize 

class ServerConfig(BaseModel):
    ram: ByteSize 

s = ServerConfig(ram="5GB")
print(s)
print(s.ram.human_readable())

print("-"*50)

# Json 
from pydantic import BaseModel, ValidationError , Json

class Config(BaseModel):
    settings: Json[dict[str, int]]

val = '{"age":10, "class":12}'

c = Config(settings=val)
print(c)




