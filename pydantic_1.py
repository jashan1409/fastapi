from pydantic import BaseModel, Field,EmailStr,AnyUrl
from typing import List, Optional,Dict,Annotated

class Patient(BaseModel):
    
    #all the fields are compulsory by default
    name:Annotated[str,Field(max_length=50,title='name of person',description='name of person in less than 50 characters')]#type hinting
    age:int=Field(gt=0,lt=120,strict=True)#constrain added on the age
    #strict=true means now it will no longer be able to perform typecasing on its own
    email:EmailStr #used for validation of emails
    linkedin:AnyUrl
    weight:Annotated[float,Field(gt=0,lt=120,default=0)] 
    #basically we are declaring weight with datatype float and data validation and some default value
    married:Optional[bool]=False #optinal fields means it can be None or provided
    allergies:List[str] #it basically act as a array of strings
    contact_details:Dict[str,str]#dictionary with keys and values as strings
    
patient_info={
    'name':'jashanjit',
    'age':25,
    'email':"abc@gmail.com",#data validation of a URL
    'linkedin':'https://mail.google.com/mail/u/0/#inbox',
    'weight':70.5,
    'married':True,
    'allergies':['pollen','dust'],
    'contact_details':{
        'email':'abc@gmail.com',
        'phone':'1234567890'}
}

patient_info_1={
    'name':'harman',
    'age':'25', #by default pydantic perform data typecasting on its own  sometimes we hvae to prevent it from doing so
    'weight':70.5,
    'email':"abc1@gmail.com",
    'linkedin':'https://mail.google.com/mail/u/0/#inbox',
    'allergies':['pollen','dust'],
    'contact_details':{
        'email':'abc@gmail.com',
        'phone':'1234567890'}
}


def insert_patient(patient:Patient):
    print(patient.name,patient.age,patient.weight,patient.married,patient.allergies,patient.contact_details)
    print("insert into database")
    
patient_object=Patient(**patient_info) #unpacking the dictionary into the object
patient_object_1=Patient(**patient_info_1) #unpacking the dictionary into the

insert_patient(patient_object) #valid
insert_patient(patient_object_1) #valid