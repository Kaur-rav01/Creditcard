import streamlit as st 
import pandas as pd 
import numpy as np
import pickle

with open(r'C:\Users\DELL\OneDrive\Desktop\internship_\credit_card-project2\credit_card.pkl','rb') as f:
    model=pickle.load(f)
    
st.title("Credit Card Fraud Detection")
st.write("Upload a file OR enter the values manually")

uploaded_file=st.file_uploader("Upload your csv file", type=["csv"])

if uploaded_file is not None:
    try:
        data=pd.read_csv(uploaded_file)
        st.subheader("Uploaded Data")
        st.write(data.head())
        
        predictions=model.predict(data)
        probs=model.predict_proba(data)[:,1]
        
        result_df=data.copy()
        result_df['Predictions']=predictions
        result_df['Fraud Probability (%)']=(probs*100).round(2)
        
        st.subheader("Results")
        st.write(result_df)
        
        csv=result_df.to_csv(index=False).encode|("utf-8")
        st.download_button("Download Predictions", csv, "fraud_results.csv","text/csv")
        
    except Exception as e:
        st.error("Error reading file")
        st.error(str(e))
        
else:
    st.info("No file uploaded.. You can manually enter transaction details below")
    
    with st.form("Input form"):
        st.subheader("Manual Entry")
        scaled_time=st.number_input("Time",min_value=0)
        scaled_amount=st.number_input("Amount",min_value=0.0,format="%.2f")
        
        v_features=[]
        for i in range(1,29):
            v=st.number_input(f"V{i}",value=0.0,format="%.4f")
            v_features.append(v)
            
        submit=st.form_submit_button("Predict")
        
    if submit:
        input_data=pd.DataFrame([[scaled_time]+v_features+[scaled_amount]],
                                columns=["scaled_time","scaled_amount"]+[f"V{i}" for i in range(1,29)])
        
        prediction=model.predict(input_data)[0]
        prob=model.predict_proba(input_data)[0][1]*100
        
        st.subheader("Prediction")
        
        st.write("Fraud" if prediction==1 else "Not Fraud")
        st.write(f"Fraud Probability : {prob:.2f}%")