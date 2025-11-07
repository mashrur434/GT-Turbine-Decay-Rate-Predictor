from flask import Flask, render_template, request
import pandas as pd
import pickle

import numpy as np


app = Flask(__name__)



# Load your trained model
model = pickle.load(open('RFModel.pkl', 'rb'))



@app.route('/')
def home():
    
     return render_template('index.html')
    
    


       
@app.route('/predict', methods=['POST'])
def predict():
    try:
       Lever = float(request.form.get('Lever'))
       Ship = float(request.form.get('Ship'))
       Torque = float(request.form.get('Torque'))
       revolutions = float(request.form.get('revolutions'))
       Generator= float(request.form.get('Generator'))
       Starboard = float(request.form.get('Starboard'))
       Propeller =float(request.form.get('Propeller'))
       HP_exit = float(request.form.get('HP_exit'))
       Compressor_inlet = float(request.form.get('Compressor_inlet'))
       GT_exit = float(request.form.get('GT_exit'))
       TurbineP_inlet = float(request.form.get('TurbineP_inlet'))
       GTP_inlet = float(request.form.get('GTP_inlet'))
       CompressorP_outlet= float(request.form.get('CompressorP_outlet'))
       GTP_exhaust = float(request.form.get('GTP_exhaust'))
       Injection =float(request.form.get('Injection'))
       Fuel_flow= float(request.form.get('Fuel_flow'))
       
       
       
       
       
       

       

       

       features = pd.DataFrame([[Lever,
             Ship,Torque, revolutions, Generator,Starboard,Propeller,HP_exit,
              Compressor_inlet,GT_exit,TurbineP_inlet,GTP_inlet,CompressorP_outlet,GTP_exhaust,Injection,Fuel_flow
            ]], columns=[
            'Lever position','Ship speed (v)', 'Gas Turbine (GT) shaft torque (GTT) [kN m]', 'GT rate of revolutions (GTn) [rpm]', 'Gas Generator rate of revolutions (GGn) [rpm]',
             'Starboard Propeller Torque (Ts) [kN]','Port Propeller Torque (Tp) [kN]','Hight Pressure (HP) Turbine exit temperature (T48) [C]','GT Compressor inlet air temperature (T1) [C]',
             'GT Compressor outlet air temperature (T2) [C]','HP Turbine exit pressure (P48) [bar]','GT Compressor inlet air pressure (P1) [bar]',
             'GT Compressor outlet air pressure (P2) [bar]','GT exhaust gas pressure (Pexh) [bar]','Turbine Injecton Control (TIC) [%]',
             'Fuel flow (mf) [kg/s]'])  

       
   

           

      

        # ✅ Do NOT encode manually
       
        # ✅ Let model pipeline handle encoding
       prediction = model.predict(features)[0]

       return f" Turbine Decay Rate : {round(prediction, 2)}"

    except Exception as e:
        raise e

       
       

















       


if __name__ == '__main__':
    app.run(debug=True)
