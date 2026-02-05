from sqlalchemy.orm import Session
import schemas
import models

def create_insurance(db:Session,data:schemas.Model_input,prediction:int):
    db_data=models.Insurance(
        age=data.age,
        bmi=data.bmi,
        children=data.children,
        smoker_encoded=data.smoker_encoded,
        prediction=prediction
    )
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

