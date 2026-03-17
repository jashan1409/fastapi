from pydantic import BaseModel, Field
from typing import List, Optional


def insert_patients_info(name:str,age:int): #type hinting
#the problem with type hinting is that it does not enforce the type at runtime it only suggests the type
    if age <0: #data validation
        raise ValueError("Age cannot be negative")
    
    if type(name) is not str or type(age) is not int:
        raise TypeError("Invalid type for name or age")
    else:
        print(name,age)
        print("print into database")
        
def update_patients_info(name:str,age:int): #type hinting
#the problem with type hinting is that it does not enforce the type at runtime it only suggests the type
    if age <0: #data validation
        raise ValueError("Age cannot be negative")
    if type(name) is not str or type(age) is not int:
        raise TypeError("Invalid type for name or age")
    else:
        print(name,age)
        print("update into database")
    
    
insert_patients_info('jashanjit',25) #valid
#insert_patients_info('jashanjit',25.5) #invalid, raises TypeError
update_patients_info('jashanjit',25) #valid

#but there is problem with approach it is not scalable will not work with large codebase

class Patient(BaseModel):
    name:str#type hinting
    age:int
    
patient_info={'name':'jashanjit','age':25}

patient_object=Patient(**patient_info) #unpacking the dictionary into the object
#basically it first perfoms data validation and then creates the object
def insert_patient(patient:Patient):
    print(patient.name,patient.age)
    print("insert into database")
    

insert_patient(patient_object) #valid
