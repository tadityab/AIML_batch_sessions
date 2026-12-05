# BWT Sessions — AIML Engineer Batch

Welcome to the **BWT AIML Engineer Batch** repository! This repo contains live session notebooks, Python scripts, sample datasets, and hands-on practice exercises covering **Object-Oriented Programming (OOP)**, **Python Type Hints**, **Pydantic v2**, and **FastAPI**.

---

## Course Roadmap & Progress

| Module | Topic | Status | Location |
| :--- | :--- | :--- | :--- |
| **Module 1** | Object-Oriented Programming (OOP) | Completed | [OOPs/](./OOPs) |
| **Module 2** | Python Type Hints | Completed | [fastapi/typehint_session1.py](./fastapi/typehint_session1.py) |
| **Module 3** | Pydantic v2 (Validation & Serialization) | Completed | [fastapi/](./fastapi) |
| **Module 4** | FastAPI Fundamentals & APIs | In Progress (WIP) | [fastapi/](./fastapi) |

---

## Repository Structure

```text
AIML_batch_sessions/
├── OOPs/
│   ├── session1.ipynb                  # Classes, objects, __init__, class vs instance variables
│   ├── session2.ipynb                  # Inheritance, super(), encapsulation, abstraction, polymorphism
│   ├── session3.ipynb                  # Decorators, @property, setters, and deleters
│   └── student_lab.ipynb               # Week 1 hands-on OOP exercises
├── fastapi/
│   ├── __init__.py
│   ├── typehint_session1.py            # Python Type Hints (primitives, generics, unions, Literal, Enum)
│   ├── pyadantic_session1.py           # Pydantic BaseModel, coercion, ValidationError, required/nullable
│   ├── pydantic_session2.py            # Optional fields, defaults, Field(default_factory=...), LLM example
│   ├── pydantic_session3.py            # Numeric/string/list constraints, Annotated, strict/frozen/exclude
│   ├── pydantic_session4.py            # Rich types (Literal, StrEnum, UUID, dates, SecretStr, HttpUrl, etc.)
│   ├── pydantic_session5.py            # model_validate, model_dump, export filters, TypeAdapter, nested models
│   ├── data/
│   │   └── students_v1.json            # Sample student dataset for TypeAdapter JSON validation
│   └── practice_questions/
│       └── question1.md                # 12-question (100-point) practice set (OOP, Type Hints, Pydantic v2)
├── requirement.txt                     # Base Python dependencies
└── README.md                           # Course guide and session index
```

---

## Session Breakdown

### Module 1: Object-Oriented Programming (`OOPs/`)

| Session | Key Topics Covered |
| :--- | :--- |
| [session1.ipynb](./OOPs/session1.ipynb) | Classes and objects (`Employee`), `__init__`, instance attributes & methods, class variables (`raise_amount`, `no_emp`). |
| [session2.ipynb](./OOPs/session2.ipynb) | Inheritance (`Vehicle` / `Car`), `super()` & MRO, method overriding, encapsulation (`__bal` private attribute), abstraction (`ABC`, `@abstractmethod`), polymorphism & duck typing (`PaymentGateway`, `Notification`). |
| [session3.ipynb](./OOPs/session3.ipynb) | Function decorators (`@print_decorator`), `@property`, `@<attr>.setter`, and `@<attr>.deleter`. |
| [student_lab.ipynb](./OOPs/student_lab.ipynb) | Week 1 student practice lab (`Car`, `BankAccount`, `StudentTracker`). |

---

### Module 2: Python Type Hints (`fastapi/`)

| Session | Key Topics Covered |
| :--- | :--- |
| [typehint_session1.py](./fastapi/typehint_session1.py) | Dynamic typing vs. passive type hints, primitives (`str`, `int`, `bool`, `bytes`, `float`), `Any`, generic collections (`list`, `tuple`, `set`, `dict`), Union & optional syntax (`\|`, `str \| None`), `collections.abc.Iterable`, custom classes as types, `Literal`, and `Enum`. |

---

### Module 3: Pydantic v2 (`fastapi/`)

| Session | Key Topics Covered |
| :--- | :--- |
| [pyadantic_session1.py](./fastapi/pyadantic_session1.py) | Plain Python class vs. `BaseModel`, dictionary unpacking (`**raw_data`), lax coercion vs. lossy coercion errors, `ValidationError` inspection (`error_count()`, `errors()`), required non-nullable vs. required nullable (`str \| None`) fields. |
| [pydantic_session2.py](./fastapi/pydantic_session2.py) | Optional fields & defaults, default validation (`validate_default=True`), `Field(default_factory=...)` for fresh `UUID` / UTC `datetime` / mutable collections and dynamic factories, `Field(description=...)`, real-world `LLMChatRequest` example, and `ExperimentRun` exercise. |
| [pydantic_session3.py](./fastapi/pydantic_session3.py) | Numeric constraints (`gt`, `le`, `lt`, `multiple_of`, `allow_inf_nan`, `Decimal`, `PositiveInt`), reusable `Annotated` + `StringConstraints` (`strip_whitespace`, `to_upper`, `pattern`), list length & element bounds (`repr=False`), `strict=True`, `frozen=True`, and `exclude=True`. |
| [pydantic_session4.py](./fastapi/pydantic_session4.py) | Rich & domain types: `Literal`, `StrEnum`, `UUID`, `PastDate`, `AwareDatetime`, `SecretStr`, `HttpUrl`, `EmailStr`, `FilePath`, `ByteSize`, and `Json[T]`. |
| [pydantic_session5.py](./fastapi/pydantic_session5.py) | Deserialization (`model_validate`, `model_validate_json`), serialization (`model_dump`, `model_dump(mode="json")`, `model_dump_json`), export filters (`include`, `exclude`, `exclude_none`, `exclude_defaults`, `exclude_unset`), bulk JSON array parsing with `TypeAdapter` on [students_v1.json](./fastapi/data/students_v1.json), and nested models with nested exclusions (`__all__`). |

---

### Module 4: FastAPI (Upcoming / WIP)

Building directly on **Python Type Hints** and **Pydantic v2**, upcoming FastAPI sessions will cover:
- Creating routes (`GET`, `POST`, `PUT`, `DELETE`) and running apps with Uvicorn
- Path parameters, query parameters, and automatic type validation
- Request bodies and response models using Pydantic `BaseModel`
- Interactive API documentation with Swagger UI (`/docs`) and ReDoc (`/redoc`)

---

## Practice Labs & Assignments

1. **[Week 1 OOP Student Lab](./OOPs/student_lab.ipynb)** — 3 guided exercises covering `Car`, `BankAccount`, and `StudentTracker`.
2. **[FastAPI, Type Hints & Pydantic Practice Questions](./fastapi/practice_questions/question1.md)** — 12-question (100-point) assessment set:
   - **Part 1:** Basic Python & OOP (Q1–Q3, 20 pts)
   - **Part 2:** Python Type Hints (Q4, 8 pts)
   - **Part 3:** Pydantic v2 Core, Defaults & Constraints (Q5–Q8, 36 pts)
   - **Part 4:** Pydantic v2 Rich Types, Serialization & `TypeAdapter` (Q9–Q12, 36 pts)

---

## Getting Started (For Students)

### Prerequisites
- **Python 3.12+** (required for `datetime.UTC`, `StrEnum`, and PEP 604 `|` union syntax)
- **Git**

### Clone & Environment Setup

```bash
git clone https://github.com/tadityab/AIML_batch_sessions.git
cd AIML_batch_sessions
python -m venv .venv
```

Activate the virtual environment:

- **Windows (PowerShell):**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

Install base dependencies and session packages:

```bash
pip install -r requirement.txt
pip install "pydantic[email]" fastapi uvicorn jupyter
```

> **Note:** `"pydantic[email]"` installs `email-validator`, which is required for `EmailStr` in [pydantic_session4.py](./fastapi/pydantic_session4.py).

### Running the Sessions

- **OOP Notebooks:** Open `OOPs/session1.ipynb`–`session3.ipynb` and `OOPs/student_lab.ipynb` in VS Code (with the Jupyter extension) or launch `jupyter notebook`.
- **Python Scripts:** Run any session file from the repository root:
  ```bash
  python fastapi/typehint_session1.py
  python fastapi/pyadantic_session1.py
  python fastapi/pydantic_session2.py
  python fastapi/pydantic_session3.py
  python fastapi/pydantic_session4.py
  python fastapi/pydantic_session5.py
  ```

> **Path Note:** [pydantic_session4.py](./fastapi/pydantic_session4.py) (`FilePath`) and [pydantic_session5.py](./fastapi/pydantic_session5.py) ([students_v1.json](./fastapi/data/students_v1.json)) currently reference local Windows paths (`D:\BWT2026\AIML_batch_sessions\...`). Update those path strings to match your local folder if you run them from a different directory.
