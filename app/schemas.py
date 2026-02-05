from pydantic import BaseModel,EmailStr,Field
from typing import Optional
class Model_input(BaseModel):
    age: int
    bmi: int
    children: int
    smoker_encoded: int=Field(...,ge=0,le=1)
class Output_Schema(BaseModel):
     prediction:int
     id:int