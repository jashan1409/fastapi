from pydantic import BaseModel



class Address(BaseModel):
    city:str
    state:str
    pin:str
class Patient(BaseModel):
    name:str
    gender:str
    age:int
    address:Address #using one model in another
    
address_dict={'city':'Patiala','state':'Punjab','pin':'147001'}

address_dict1=Address(**address_dict)

patient_dict1={'name':'jashan','gender':'male','age':34,'address':address_dict1}
    
    
patient_dict=Patient(**patient_dict1)

print(patient_dict)

print(patient_dict.address.city)