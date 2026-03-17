from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field,field_validator
from typing import Literal,Annotated
import pickle
from schema.user_input import UserInput
import pandas as pd
from model.prediction import predict_output
# import the ml model
from schema.prediction_response import PredictionResponse


with open(r"C:\Users\Jashanjit Singh\Desktop\fastapi\ml_model_api\model\model.pkl","rb") as f:
    model=pickle.load(f)
    

app=FastAPI() 


        
@app.post('/predict',response_model=PredictionResponse) #response model is used to validate api output
def predict_premium(data: UserInput):
    
    
    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }
    
    try:
    
        prediction = predict_output(user_input)
        
        return JSONResponse(status_code=200, content={'predicted_category': prediction})
    except Exception as e:
        
        return JSONResponse(status_code=500,content={'predicted_category':e})
        
        
    
    

    return JSONResponse(status_code=200, content={'predicted_category': prediction})




@app.get('/')
def hello():
    return {'message':'my api hosted here'}

@app.get('/health')
def health_check():
    return {
        'status':'OK',
        'version':"1.0.0"
    }
      


