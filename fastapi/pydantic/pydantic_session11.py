from getopt import getopt
from typing import Annotated
from pydantic import BaseModel, ValidationError, validate_call, Field, ConfigDict, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# @validate_call 
# Before
def print_no_of_books(name: str, cnt: int) -> str:
    return f"{name} has {cnt} books."

print(print_no_of_books("Ram","Five"))

print("-" * 20)
# After
@validate_call
def print_no_of_books(name: str, cnt: int) -> str:
    return f"{name} has {cnt} books."

try:
    print(print_no_of_books("Ram","Five"))
except ValidationError as e:
    print(e.errors()[0]['loc']," ",e.errors()[0]['msg'])

print("-" * 20)
# 
@validate_call 
def print_books(
    name: Annotated[str, Field(min_length=2)],
    cnt: Annotated[int, Field(ge=1)]) -> str:
    return f"{name} has {cnt} books."

print(print_books("Ram",1))

# Try negative scenario 

print("-" * 50)

# Validate_return | ConfigDict (strict)

@validate_call(validate_return=True,config = ConfigDict(strict=True))
def sum_number(a:int, b:int) -> int:
    return a + b 

print(sum_number(1,2))

print("-" * 20)

try:
    print(sum_number("2", 10))
except ValidationError as e:
    print(e.errors()[0]['loc']," ",e.errors()[0]['msg'])

print("-" * 50)

# Pydantic-setting 
"""
- DEV - DEVELOPEMTN 
- REVIEW - 
- PRODUCTION - 

- STAGING - DEV, QA, UAT 
- PRODUCTION - GO LIVE
"""

import os 

os.environ['PORT']='8000'
os.environ['MODEL_NAME']='gpt'
os.environ['API_KEY']='jsld-aslk-asldkj'

model_port = os.getenv('PORT')
print(model_port)

print("-" * 20)

class SimpleSettings(BaseSettings):
    port: int 
    model_name: str 
    api_key: str 

s = SimpleSettings()
print(s)

print("-" * 50)
# .env file uses 

# D:\BWT2026\AIML_batch_sessions\fastapi\.env

class DotEnvSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file = r"D:\BWT2026\AIML_batch_sessions\fastapi\.env",
        env_file_encoding='utf-8',
        extra='ignore'
    )
    port: int = 3000 
    api_key: SecretStr  

print(DotEnvSettings())

# Try how can you change env configuration value on the fly 

print("-" * 50)

# Environment specific configuration  

"""
environment specific
DEV_API_KEY 
PROD_API_KEY 

DEV_LLM__API_KEY 

DEV_DB__API_KEY

"""

class LLMSub(BaseModel):
    model: str 
    temperature: float = 0.4 

class PrefixSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix='DEV_',
        env_nested_delimiter='__',
        extra='ignore'
    )
    api_key: SecretStr
    llm: LLMSub = Field(default_factory=LLMSub)

os.environ['DEV_API_KEY']= "asldj-asd-add"
os.environ['DEV_LLM__MODEL']="gpt"

print(PrefixSettings())

print("-" * 50)

# model_json_schema() 
# Field(description=)

class LLMExport(BaseModel):
    topic: str = Field(description="Main topic of model")
    temperature: float = Field(ge=0.0, le=1.0, description="Model Temperature Setting")
    tags: list[str] = Field(default_factory=list, 
    description="Required Tags")

print(LLMExport.model_json_schema())

print("-" * 20)
import json
print(json.dumps(LLMExport.model_json_schema(),indent=2))

