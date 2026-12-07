from flask import Flask , render_template , request
import pandas as pd 
import joblib 
app =Flask(__name__)
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

model = joblib.load(MODEL_PATH)
sex_map  = {
    "male" : 1 , 
    "female" : 0 
} 
smoker_map = {
    "yes" : 1, 
    "no" :  0
}

region_map = {
    "northeast" : 0 , 
    "northwest" : 1, 
    "southeast" : 2 , 
    "southwest" : 3 
}
@app.route( "/" , methods = ["GET"])
def home() :
    return render_template("index.html")
@app.route("/predict" , methods = ["POST"])
def predict():
    try : 
        # take input 
        age = int( request.form["age"])
        sex = request.form["sex"].lower()
        bmi = float( request.form["bmi"])
        children = int ( request.form["children"])
        smoker = request.form["smoker"].lower()
        region = request.form["region"].lower()
        charges = float(request.form["charges"])
        ## encode 
        sex = sex_map.get(sex)
        smoker = smoker_map.get(smoker)
        region = region_map.get(region)
        df = pd.DataFrame({
            "age": [age] , 
            "sex" : [sex] , 
            "bmi" : [bmi]  , 
            "children": [children] , 
            "smoker" : [smoker]  , 
            "region" : [region] , 
            "charges" : [charges]
            
        })
        ## create Dataframe 
        df["bmi_smoker "] = df["bmi"]* (df["smoker"])
        df["bmi_age"] = df["bmi"]* (df["age"])
         ## verify cols 
        df  = df[[ 
                  "age" ,  
                  "sex" ,  
                  "bmi" ,   
                  "children" , 
              "smoker" , 
            "region" , 
            "charges" , 
            "bmi_smoker " , 
            "bmi_age" 
        ]]
        prediction =    model.predict(df)[0]
        probability = model.predict_proba(df)[0][1]
        if prediction == 1 : 
            result = "Insurance Claim"
        else : 
           result = "No Insurance Claim"
        return render_template(
            "result.html" , 
            prediction = result , 
            probability   = round( probability*100 , 2)
        )    
    except Exception as e : 
        return render_template ("result.html" , 
                                prediction = "Error" , 
                                probability =  0 )    
        
        
if  __name__ == "__main__"  : 
    app.run(debug = True , host = "0.0.0.0") 
         
        