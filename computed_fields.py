from pydantic import BaseModel, EmailStr, AnyUrl, Field,field_validator,model_validator,computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height:float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @computed_field #it creates new attributing using existing attributes
    @property
    def bmi(self)->float: #we get another field bmi which is float
        return self.weight/(self.height)**2
    
patients_info={
    'name':'hero',
    'email':'abc@hdfc.com',
    'age':23,
    'weight':65.5,
    'height':1.90,
    'married':True,
    'allergies':['pollen'],
    'contact_details':{
        'phone_no':'7867867866'
    }
}

patients_1=Patient(**patients_info) #basica;;y flow is first it performs validation and then type casting
    
def insert_patient(patient:Patient):
    print(patient.name,patient.age,patient.weight,patient.married,patient.allergies,patient.contact_details)
    print("insert into database")
    print(patient.bmi)
    
    
insert_patient(patients_1)