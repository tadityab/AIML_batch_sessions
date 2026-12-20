from pydantic import BaseModel, field_validator, ValidationError, Field, ValidationInfo, model_validator, BeforeValidator, AfterValidator, field_serializer, PlainSerializer, SecretStr, model_serializer, SerializationInfo
from typing import Any, Annotated
from datetime import datetime, date
from typing import Self

# ValidationInfo 
print("="*20)
class PriceValidate(BaseModel):
    min_price: float = Field(ge=0)
    max_price: float 

    @field_validator("max_price")
    @classmethod 
    def check_max_price(cls, v: float, info: ValidationInfo) -> float:
        print(info.data)
        if "min_price" in info.data and v < info.data["min_price"]:

            raise ValueError(f"{info.field_name} cannot be less than min_price..!")
        return v 

print(PriceValidate(min_price="100", max_price="150"))
print("="*20)
try: 
    PriceValidate(min_price="100", max_price="50")
except ValidationError as e: 
    print(e.errors()[0]['msg'])


print("="*20)
class PriceValidate(BaseModel):
    max_price: float  = Field(le=1000)
    min_price: float

    @field_validator("min_price")
    @classmethod 
    def check_max_price(cls, v: float, info: ValidationInfo) -> float:
        print(info.data)
        if "max_price" in info.data and v > info.data["max_price"]:
            raise ValueError(f"{info.field_name} cannot be less than min_price..!")
        return v 

print(PriceValidate(max_price="150", min_price="100"))
print("="*20)



print("-" * 50)

# ModelValidator 

class VacationDates(BaseModel):
    start:date 
    end: date

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.end < self.start: 
            raise ValueError("end date should be less than start date")
        return self 

 
print(VacationDates(start="2026-12-25", end="2026-12-31"))

try: 
    VacationDates(start="2026-12-25", end="2026-12-01")
except ValidationError as e: 
    print(e.errors()[0]['msg'])

print("-" * 50)

# @model_validator(mode="before")

class LLMJob(BaseModel):
    prompt: str 

    @model_validator(mode="before")
    @classmethod
    def map_values(cls, data: Any) -> Any: 
        if isinstance(data, dict) and "question" in data and "prompt" not in data: 
            return {**data, "prompt":data["question"]}
        return data 


print(LLMJob(question="Explain fastAPI"))

print("-" * 50)

# Reusable Functional Validators 
# BeforeValidator and AfterValidator 

def parse_currency(v: Any) -> Any:
    return v.replace("$","").replace(",","").strip() if isinstance(v, str) else v

RupeeValidator = Annotated[
    float, 
    BeforeValidator(parse_currency),
    AfterValidator(lambda x: round(x,2))
]

class Invoice(BaseModel):
    total: RupeeValidator
    item: str 

print(Invoice(total="$1,234.503", item="laptop"))

print("-" * 50)

from datetime import date, datetime
from typing import Annotated, Any
from pydantic import BaseModel, ValidationError, WrapValidator

def parse_flex_date(v: Any, handler) -> date:
    try:
        return handler(v)                                   # 1. Try standard ISO first!
    except ValidationError:
        if isinstance(v, str):
            return datetime.strptime(v.strip(), "%d/%m/%Y").date()  # 2. Backup DD/MM/YYYY!
        raise

FlexibleDate = Annotated[date, WrapValidator(parse_flex_date)]

class StudentExam(BaseModel):
    name: str
    exam_date: FlexibleDate

print(StudentExam(name="Ram", exam_date="2026-12-20"))      # ISO works!
print(StudentExam(name="Shyam", exam_date="20/12/2026"))    # Indian format ALSO works!
# Output:
# name='Ram' exam_date=datetime.date(2026, 12, 20)
# name='Shyam' exam_date=datetime.date(2026, 12, 20)

print("-" * 50)

# Seralizer 
# @field_serializer 

class ExamScore(BaseModel):
    student: str
    mark: float 

    @field_serializer("mark", when_used="json")
    def valid_json(self, v: float) -> float:
        return round(v,2)

es = ExamScore(student="ram", mark="85.1212212")
print(es.model_dump())
print(es.model_dump(mode="json"))
print(es.model_dump_json())

print("-" * 50)

# PlainSerializer 

FormattedDoller = Annotated[
    RupeeValidator,
    PlainSerializer(lambda v: f"${v:.2f}", when_used="json")
]

class Bill(BaseModel):
    amount: FormattedDoller 

b = Bill(amount="$1,234.1234")

print(b.model_dump())
print(b.model_dump(mode="json"))

print("-" * 50)


class SafeProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None = None

    @model_serializer(mode="wrap")
    def uppercase_in_json(self, handler, info: SerializationInfo) -> dict:
        data = handler(self)
        if info.mode == "json" and "provider" in data:
            data["provider"] = data["provider"].upper()
        return data


cfg = SafeProviderConfig(provider="openai", api_key="sk-secret")
print("Python mode:", cfg.model_dump(exclude={"api_key"}, exclude_none=True))
print("JSON mode:  ", cfg.model_dump(mode="json", exclude={"api_key"}, exclude_none=True))

print("-" * 50)

class ProblemProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None = None

    @model_serializer 
    def custom_func(self) -> dict:
        return {"provider": self.provider, 
        "api_key": self.api_key.get_secret_value(),
        "fallback": self.fallback}

ppc = ProblemProviderConfig(
    provider="GPT",
    api_key = "asdlfjaslkdfjlks"
)

print(ppc.model_dump(exclude={"api_key"}, exclude_none=True))

# Assignment 

"""
1. Create `UserSignup(username, password, confirm_password)` using `@field_validator` (password length `>= 8` and contains a digit) and `@model_validator(mode='after')` (matching passwords).
2. Build a reusable `CleanTagList = Annotated[list[str], BeforeValidator(...)]` that splits a comma-separated string into lowercase, stripped, deduplicated tags.
3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.
"""