from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Optional, Annotated


class ContactDetails(BaseModel):
    """Structured contact information for a patient."""
    phone: str
    address: Optional[str] = None


class Patient(BaseModel):
    """
    Patient data model with strict validation and type safety.
    """

    name: Annotated[
        str,
        Field(
            max_length=50,
            title="Patient Name",
            description="Full name of the patient (max 50 characters)",
            examples=["Nitish Kumar", "Amit Sharma"],
        ),
    ]

    email: EmailStr
    linkedin_url: AnyUrl

    age: Annotated[int, Field(gt=0, lt=120)]
    weight: Annotated[float, Field(gt=0, strict=True)]

    married: Optional[bool] = Field(
        default=None,
        description="Marital status of the patient",
    )

    allergies: Optional[List[str]] = Field(
        default=None,
        max_length=5,
        description="List of known allergies (max 5)",
    )

    contact_details: ContactDetails

    # =============================
    # VALIDATORS
    # =============================
    @field_validator("name")
    @classmethod
    def normalize_name(cls, value: str) -> str:
        """Ensure name is properly formatted."""
        return value.strip().title()

    @field_validator("allergies")
    @classmethod
    def validate_allergies(cls, value: Optional[List[str]]) -> Optional[List[str]]:
        """Ensure allergies are clean and non-empty."""
        if value:
            return [item.strip().lower() for item in value if item.strip()]
        return value


# =============================
# BUSINESS LOGIC
# =============================
def update_patient_data(patient: Patient) -> dict:
    """
    Process and return structured patient data.
    """

    return {
        "name": patient.name,
        "age": patient.age,
        "married": patient.married,
        "allergies": patient.allergies,
        "contact": patient.contact_details.model_dump(),
        "status": "updated",
    }


# =============================
# EXAMPLE USAGE
# =============================
if __name__ == "__main__":

    patient_info = {
        "name": " nitish ",
        "email": "abc@gmail.com",
        "linkedin_url": "http://linkedin.com/in/nitish",
        "age": "30",  # automatic type coercion
        "weight": 75.2,
        "contact_details": {
            "phone": "2353462",
            "address": "Delhi"
        },
        "allergies": [" Dust ", "Pollen"]
    }

    patient = Patient(**patient_info)

    updated_data = update_patient_data(patient)

    print(updated_data)