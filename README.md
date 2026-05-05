# 🚀 Pydantic + Python Typing Crash Course

A practical crash course covering **Pydantic (v2)** and **Python typing** for building robust, validated, and production-ready data models.

This repository focuses on combining:
- ✔ Strong type safety (`typing`)
- ✔ Data validation (`pydantic`)
- ✔ Clean and structured data modeling

---

## 📚 Topics Covered

### 1. Pydantic Introduction
- `BaseModel` fundamentals
- Type enforcement using Python typing
- Parsing and validation of input data

👉 File: `examples/pydantic_intro.py`

---

### 2. Python Typing Essentials
- `List`, `Dict`, `Optional`, `Union`
- Type hints for structured data
- Combining typing with validation

---

### 3. Field Validators
- Custom validation using `@field_validator`
- Pre/post validation
- Data cleaning and constraints

👉 File: `examples/field_validator.py`

---

### 4. Model Validators
- Cross-field validation
- Ensuring consistency across attributes
- Business rule enforcement

👉 File: `examples/model_validator.py`

---

### 5. Computed Fields
- Derived attributes using `@computed_field`
- Dynamic values from existing fields

👉 File: `examples/computed_field.py`

---

### 6. Nested Models & Serialization
- Nested schemas using typing
- JSON serialization (`model_dump`)
- Structured API-ready outputs

👉 File: `examples/nested_models_serialization.py`

---

## 🧩 Key Concepts

This repo demonstrates how to combine:

```python
from typing import List, Optional
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: Optional[int]
    skills: List[str]