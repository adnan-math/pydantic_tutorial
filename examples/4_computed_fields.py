from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict


class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float  # kg
    height: float  # meters
    is_married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    # -----------------------------
    # Derived field
    # -----------------------------
    @computed_field
    @property
    def bmi(self) -> float:
        """
        Compute Body Mass Index (BMI) from weight and height.
        """
        if self.height <= 0:
            raise ValueError("Height must be greater than 0")

        return round(self.weight / (self.height ** 2), 2)


# -----------------------------
# Business Logic Layer
# -----------------------------
def process_patient_record(patient: Patient) -> None:
    """Handle validated patient data."""
    print(f"Name        : {patient.name}")
    print(f"Age         : {patient.age}")
    print(f"Married     : {patient.is_married}")
    print(f"Allergies   : {', '.join(patient.allergies)}")
    print(f"BMI         : {patient.bmi}")
    print("Status      : Record processed successfully")


# -----------------------------
# Example Usage
# -----------------------------
patient_data = {
    "name": "adnan",
    "email": "abc@icici.com",
    "age": "65",
    "weight": 75.2,
    "height": 1.72,
    "is_married": True,
    "allergies": ["pollen", "dust"],
    "contact_details": {
        "phone": "2353462",
        "emergency": "235236"
    }
}

patient = Patient(**patient_data)

process_patient_record(patient)