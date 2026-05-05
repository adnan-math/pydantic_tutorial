from pydantic import BaseModel, EmailStr, model_validator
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
    # Cross-field validation
    # -----------------------------
    @model_validator(mode="after")
    def validate_emergency_contact(self) -> "Patient":
        """
        Ensure elderly patients have an emergency contact.
        """
        if self.age > 60 and "emergency" not in self.contact_details:
            raise ValueError(
                "Patients older than 60 must provide an emergency contact"
            )
        return self


# -----------------------------
# Business Logic Layer
# -----------------------------
def process_patient_record(patient: Patient) -> None:
    """Process validated patient data."""
    print(f"Name        : {patient.name}")
    print(f"Age         : {patient.age}")
    print(f"Married     : {patient.is_married}")
    print(f"Allergies   : {', '.join(patient.allergies)}")
    print("Status      : Updated successfully")


# -----------------------------
# Example Usage
# -----------------------------
patient_data = {
    "name": "adnan",
    "email": "abc@hbl.com",
    "age": "65",
    "weight": 75.2,
    "is_married": True,
    "allergies": ["pollen", "dust"],
    "contact_details": {
        "phone": "235236",
        "emergency": "235236"
    }
}

patient = Patient(**patient_data)

process_patient_record(patient)