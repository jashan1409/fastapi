from fastapi import FastAPI,Path,HTTPException,Query
from pydantic import BaseModel, EmailStr, AnyUrl, Field,field_validator,model_validator,computed_field
from fastapi.responses import JSONResponse
from typing import Optional,List,Annotated,Literal
app=FastAPI()

import json
def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)


class Patient(BaseModel):
    id:Annotated[str,Field(...,description='id of patient',examples=['P001'])]
    name:Annotated[str,Field(...,description='name of patient')]
    city:Annotated[str,Field(...,description='city of patient')]
    age:Annotated[int,Field(...,description='age of patient',gt=0,lt=120)]
    gender:Annotated[Literal['male','female','others'],Field(...,description='gender of patient')]
    height:Annotated[float,Field(...,description='height of person in mtrs',gt=0)]
    weight:Annotated[float,Field(...,description='weight of person in kg',gt=0)]
    
    @computed_field
    @property
    def bmi(self)->float:
        bmi=self.weight/(self.height)**2
        return bmi
    
    @computed_field
    @property
    def verdict(self)->str:
        
        if self.bmi<18.5:
            return "Underweight"
        elif self.bmi<25:
            return "Normal"
        elif self.bmi<30:
            return "Normal"
        else:
            return "Overweight"
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]

def load_data():  # returns data of the JSON file
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data

@app.get("/")# root endpoint get request
def read_root():
    return {"Hello": "World"}

@app.get("/about")
def about():
    return {"About": "jj is sexiest man alive who gangbangs with 4 girls at one time"}

@app.get("/views") #retrive all patients data
def view():
    data=load_data()
    
    return data


@app.get("/patient/{patient_id}") #patient id is path parameters and is dynamic
def view_patient(patient_id:str=Path(...,description='ID of person',example='P001')):
    
    data=load_data()
    
    if patient_id in data:
        return data[patient_id]
    
    raise HTTPException(status_code=404,detail='resource_not_found')
    
    
@app.get('/sort')
def sorting_patients(sort_by:str=Query(...,description='sort on basis of height'),order:str=Query('asc',description='order in which sorted')):
    
    valid_fields=['height','weight','bmi']
    
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail="invalid fields")
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail='invalide order')
    
    data=load_data()
    
    sort_data=sorted(data.values(),key=lambda x:x[sort_by],reverse=(order=='desc'))
    
    return sort_data

@app.post("/create")
def create_patient(patient:Patient):#automatic data validation is performed at this step by pydantic
    #load existing data
    data=load_data()
    
    #check if patient id exists
    if patient.id in data: #if id already exists raise an error
        raise HTTPException(status_code=400,detail="patient already added")
    
    # new patient added to database
    data[patient.id]=patient.model_dump(exclude=['id']) #add into data with key as patient_id
    #model_dump for converting into dictionary
    save_data(data)#data saved into json
    
    return JSONResponse(status_code=201,content={'message':'patient created successfuly'})
    
@app.put("/edit/{patient_id}")
def update_patient(patient_id:str,patient_update:PatientUpdate):
    
    data=load_data()
    
    if patient_id not in data:
        raise HTTPException(status_code=404,detail='patient_data_not_find')
    
    existing_patient_info=data[patient_id] #this is dictionary
    
    #lets convert patient_update to dictionary as well
    
    updated_patient_info=patient_update.model_dump(exclude_unset=True)#consist of only those values for which value needs to be updated
    
    for key,value in updated_patient_info.items():
        existing_patient_info[key]=value
    #see we need to convert existing_patient_info to pydantic object the reason of doing this is simple
    #now we have made changes in weight section 
    #so automatically changes must be reflected in bmi 
    #thats why i am creating an pydantic object .when we create pydantic object everything will update on its own
    
    existing_patient_info['id']=patient_id #we need to add id column in existing_patient_info 
    
    existing_patient_info['id'] = patient_id
    patient_pydantic_obj = Patient(**existing_patient_info)

    # -> pydantic object -> dict
    existing_patient_info = patient_pydantic_obj.model_dump(exclude='id')

    # add this dict to data
    data[patient_id] = existing_patient_info

    # save data
    save_data(data)
    
    return JSONResponse(status_code=200,content={'details':'updated successfuly'})

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    # load data
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')

    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200, content={'message': 'patient deleted'})
