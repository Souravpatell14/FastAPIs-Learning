from pydantic import BaseModel, computed_field


class Patient(BaseModel):
    name: str
    height: float  # meters mein
    weight: float  # kg mein

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)


p = Patient(name="Nitish", height=1.75, weight=75.2)
print(p.bmi)  # 24.56
print(p.model_dump())  # {'name': 'Nitish', 'height': 1.75, 'weight': 75.2, 'bmi': 24.56}
