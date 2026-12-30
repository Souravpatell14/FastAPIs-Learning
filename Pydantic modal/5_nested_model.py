from pydantic import BaseModel


class Address(BaseModel):
    city: str
    state: str
    pin: str


class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address  # Nested Model


address_dict = {'city': 'Gurgaon', 'state': 'Haryana', 'pin': '122001'}
address1 = Address(**address_dict)

patient_dict = {
    'name': 'Nitish',
    'gender': 'male',
    'age': 35,
    'address': address1
}

patient1 = Patient(**patient_dict)

print(patient1.address.city)  # Gurgaon
print(patient1.address.pin)   # 122001
