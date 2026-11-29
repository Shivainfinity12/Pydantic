from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field

from  typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

#field_validators work for single field only, if you want to validate multiple fields then use @model_validator
#model_validator is used to validate the entire model after all fields have been validated
    # Annotated is used to add metadata to the field
    name: str
    email: EmailStr
    linkedin_url: AnyUrl
    age: int
    weight: float #kg
    height: float #mtr
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height ** 2),2)
        return bmi

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icici.com']
        # abc@gmail.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode='after') #two type of mode before and after by default after
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')


def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('inserted')

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print('bmi', patient.bmi)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('inserted')




patient_info = {'name': 'Shiva','email':'abcd@hdfc.com','linkedin_url': 'http://linkedin.com/1221', 'age': 65, 'weight': 40.5,'height': 1.72,'married':True, 'allergies': ['pollen', 'dust'], 'contact_details': {'phone': '9516345225', 'emergency': '1254632568'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)
