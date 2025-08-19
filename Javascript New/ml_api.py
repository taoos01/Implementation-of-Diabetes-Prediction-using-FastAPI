from fastapi import FastAPI
from pydantic import BaseModel # Formats of input that our model is going to need
import pickle
import json

app = FastAPI()

class model_input(BaseModel):
    # We have to mention what are all the input parameters that our model used
    Pregnancies : int
    Glucose : int
    BloodPressure : int
    SkinThickness : int
    Insulin : int
    BMI : float
    DiabetesPedigreeFunction : float
    Age : int

# loading the saved model
diabetes_model = pickle.load(open('C:/Users/Mahdi/OneDrive/Desktop/Javascript New/DiabetesModel.sav', 'rb'))

# Creating API
# @app.post('/end point of your url')
@app.post('/diabetes_prediction')

def diabetes_pred(input_parameters : model_input):
    
    # This input data will be posted into our API in the form of JSON
    input_data = input_parameters.json()
    
    # json.loads -> convetrs the data into dictionary
    input_dictionary = json.loads(input_data)

    # converting dictionaries into list
    # variable_name = input_dictionary['key']
    preg = input_dictionary['Pregnancies']
    glc = input_dictionary['Glucose']
    bp = input_dictionary['BloodPressure']
    skin = input_dictionary['SkinThickness']
    insulin = input_dictionary['Insulin']
    bmi = input_dictionary['BMI']
    dpf = input_dictionary['DiabetesPedigreeFunction']
    age = input_dictionary['Age']

    # creating list of the dictionary
    input_list = [preg, glc, bp, skin, insulin, bmi, dpf, age]
    prediction = diabetes_model.predict([input_list])
    if(prediction[0] == 0):
        return "The person is not diabetic"
    else:
        return "The person is diabetic"

# Syntax to use API
# uvicorn filename:FastAPI()
# uvicorn ml_api:app

# After entering the syntax this will give local host URL in which our FastAPI is being deployed
# PS C:\Users\Mahdi\OneDrive\Desktop\Javascript New> uvicorn ml_api:app
# INFO:     Started server process [5648]
# INFO:     Waiting for application startup.
# INFO:     Application startup complete.
# INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
