from pydantic import BaseModel, EmailStr, AnyUrl, Field,field_validator,model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @model_validator(mode='after') #performs validation in more than one fields
    def validator_emergency_number(cls,model):
        if model.age>60 and 'emergency_no' not in model.contact_details:
            raise ValueError('age above 60 must have emergency number')
        return model
    
    @field_validator('email') 
    @classmethod
    def email_validator(cls,value):#when we want to perform validation on our own according to our usecase
        
        valid_domains=['hdfc.com','icici.com']
        
        domain_name=value.split('@')[-1]
        
        if domain_name not in valid_domains:
            raise ValueError('Not a Valid domain')
        
        return value

    @field_validator('name',mode='after')
    #when model=after the value is get the one after type casting
    #before means the value we get is before type coercion
    @classmethod
    def name_validator(cls,value):
        return value.upper()
    
    @field_validator('age',mode='before')
    @classmethod
    def age_validator(cls,value):
        if 0<value<120:
            return value
        else:
            raise ValueError('invalid age')


patients_info={
    'name':'hero',
    'email':'abc@hdfc.com',
    'age':23,
    'weight':65.5,
    'married':True,
    'allergies':['pollen'],
    'contact_details':{
        'phone_no':'7867867866'
    }
}

patients_1=Patient(**patients_info) #basica;;y flow is first it performs validation and then type casting
