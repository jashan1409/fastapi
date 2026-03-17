from pydantic import BaseModel



class Address(BaseModel):
    city:str
    state:str
    pin:str
class Patient(BaseModel):
    name:str
    gender:str='male'
    age:int
    address:Address #using one model in another
    
address_dict={'city':'Patiala','state':'Punjab','pin':'147001'}

address_dict1=Address(**address_dict)

patient_dict1={'name':'jashan','gender':'male','age':34,'address':address_dict1}
patient_dict2={'name':'jashan','age':34,'address':address_dict1}    
    
patient_dict=Patient(**patient_dict1)

print(patient_dict)

print(patient_dict.address.city)

temp=patient_dict.model_dump() # converting our pydantic object to dictionary

print(temp)
print(type(temp))


temp2=patient_dict.model_dump_json() #converting our pydantic object to json

print(temp2)
print(type(temp2))

temp3=patient_dict.model_dump(include=['name']) # in include write those  attribute which i have to pass 

print(temp3)
print(type(temp3))


temp4=patient_dict.model_dump(exclude=['name']) # in exclude convert all except name

print(temp4)
print(type(temp4))

temp4=patient_dict.model_dump(include={'address':['state']}) # pass only state attribute of address attribute

print(temp4)
print(type(temp4))

temp5=patient_dict.model_dump(exclude_unset=True) # values not set during object creation not included

print(temp4)
print(type(temp4))