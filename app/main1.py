# class PredictionResponse(BaseModel):
#     prediction: int

# @app.post("/predict", response_model=PredictionResponse)
# def predicts(data: Model_input):
#     features = [[
#         data.age,
#         data.bmi,
#         data.children,
#         data.smoker_encoded
#     ]]
#     prediction = model.predict(features)[0]

#     return {"prediction": prediction}
# this code uses response model which automatically validate the output using response_model