from pydantic import BaseModel


class Address(BaseModel):
    city: str
    state: str
    pin: str


class Patient(BaseModel):
    name: str
    gender: str = "Male"
    age: int
    address: Address


patient_dict = {
    "name": "nitish",
    "age": 35,
    "address": {
        "city": "gurgaon",
        "state": "haryana",
        "pin": "122001"
    }
}

patient1 = Patient(**patient_dict)

result = patient1.model_dump(exclude_unset=True)

print(result)
print(type(result))