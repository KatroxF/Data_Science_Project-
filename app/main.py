import joblib
from fastapi import FastAPI,Depends
from typing import Optional
from database import engine,SessionLocal,Base
from sqlalchemy.orm import Session
import schemas
import create

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Load the model (only once when server starts)
model = joblib.load("model.pkl")

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()     
@app.post("/predict",response_model=schemas.Output_Schema)
def predicts(data:schemas.Model_input,db: Session = Depends(get_db)):
      features = [[
        data.age,
        data.bmi,
        data.children,
        data.smoker_encoded
    ]]
      prediction = model.predict(features)[0] #output comes in numpy.64 datatype
      
      saved=create.create_insurance(
        db=db,
        data=data,
        prediction=int(prediction)
    )
#       Reads as:

# parameter db gets value db

# parameter data gets value data

# parameter prediction gets value int(prediction)

      return schemas.Output_Schema(prediction=int(prediction),id=saved.id)

     
     
      
           
      

#Model_input → class (blueprint)

# data → instance (object)

# age, bmi, children, smoker_encoded → instance attributes

# data.age → value stored in that attribute