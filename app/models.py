from sqlalchemy import Column,Integer,String,Float,Numeric
from database import Base

class Insurance(Base):
    __tablename__="insurance_records"
    id=Column(Integer,primary_key=True,index=True)
    age=Column(Integer,nullable=False)
    bmi=Column(Numeric(4,1),nullable=False)
    children=Column(Integer,nullable=False)
    smoker_encoded=Column(Integer)
    prediction = Column(Integer, nullable=False)