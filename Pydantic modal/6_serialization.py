from pydantic import BaseModel


class Address(BaseModel):
    city: str
    state: str
    pin: str


class Patient(BaseModel):
    name: str
    gender: str = 'Male'
    age: int
    address: Address


patient1 = Patient(
    name='Nitish',
    age=35,
    address=Address(city='Gurgaon', state='Haryana', pin='122001')
)

# 1. Python Dictionary mein convert karna
print(patient1.model_dump())

# 2. Sirf kuch fields rakhna (include) ya hatana (exclude)
print(patient1.model_dump(include={'name', 'age'}))
print(patient1.model_dump(exclude={'address': {'pin'}}))  # Nested field exclude karna

# 3. Default / unset fields ko skip karna
print(patient1.model_dump(exclude_unset=True))  # 'gender' skip ho jayega

# 4. JSON String mein convert karna
print(patient1.model_dump_json(indent=2))
