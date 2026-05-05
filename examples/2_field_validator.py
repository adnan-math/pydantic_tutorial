from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Dict


class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    is_married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    # -----------------------------
    # Validators
    # -----------------------------

    @field_validator("email")
    @classmethod
    def validate_email_domain(cls, value: str) -> str:
        """Allow only specific corporate email domains."""
        allowed_domains = {"hbl.com", "ubl.com"}

        domain = value.split("@")[-1].lower()

        if domain not in allowed_domains:
            raise ValueError(f"Email domain '{domain}' is not allowed")

        return value

    @field_validator("name")
    @classmethod
    def normalize_name(cls, value: str) -> str:
        """Standardize name formatting."""
        return value.strip().upper()

    @field_validator("age")
    @classmethod
    def validate_age(cls, value: int) -> int:
        """Ensure patient age is within a valid range."""
        if 0 < value < 100:
            return value
        raise ValueError("Age must be between 1 and 99")


# -----------------------------
# Business Logic Layer
# -----------------------------

def process_patient_record(patient: Patient) -> None:
    """Example function simulating downstream processing."""
    print(f"Patient Name      : {patient.name}")
    print(f"Age               : {patient.age}")
    print(f"Marital Status    : {patient.is_married}")
    print(f"Allergies         : {', '.join(patient.allergies)}")
    print("Status            : Record processed successfully")


# -----------------------------
# Example Usage
# -----------------------------

patient_data = {
    "name": "adnan",
    "email": "abc@ubl.com",
    "age": "30",
    "weight": 75.2,
    "is_married": True,
    "allergies": ["pollen", "dust"],
    "contact_details": {
        "phone": "2353462"
    }
}

patient = Patient(**patient_data)

process_patient_record(patient)