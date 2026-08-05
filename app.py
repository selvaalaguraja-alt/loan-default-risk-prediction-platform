import streamlit as st
import time
import pandas as pd
import plotly.express as px
import pickle
import numpy as np 
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from io import BytesIO 


st.set_page_config(
    page_title="Loan Default Risk Prediction Platform",
    page_icon="🏦",
    layout="centered"
)


# Session

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False



# CSS

st.markdown("""
<style>

header{
visibility:hidden;
}

footer{
visibility:hidden;
}

#MainMenu{
visibility:hidden;
}


.stApp{

background:linear-gradient(
-45deg,
#001f3f,
#003f88,
#0074D9,
#00b4d8
);

background-size:400% 400%;

animation:bgmove 12s ease infinite;

}


@keyframes bgmove{

0%{
background-position:0% 50%;
}

50%{
background-position:100% 50%;
}

100%{
background-position:0% 50%;
}

}


/* Title */

.title{

text-align:center;
font-size:38px;
font-weight:bold;
color:white;
margin-top:80px;

animation:titlemove 1.5s;

}


@keyframes titlemove{

from{

opacity:0;
transform:translateY(-30px);

}

to{

opacity:1;
transform:translateY(0px);

}

}



/* Login Box */

.login-box{

background:white;
padding:35px;
border-radius:15px;
box-shadow:0px 5px 25px rgba(0,0,0,0.3);

animation:slide 1s ease;

}


@keyframes slide{

from{

opacity:0;
transform:translateY(40px);

}

to{

opacity:1;
transform:translateY(0px);

}

}



.stButton button{

background:#0074D9;
color:white;
width:100%;
border-radius:8px;
font-size:18px;

}


</style>

""",unsafe_allow_html=True)



# Title

st.markdown(
"""
<div class="title">

🏦 Loan Default Risk Prediction Platform

</div>

""",
unsafe_allow_html=True
)



st.write("")



# Center Login

col1,col2,col3 = st.columns([1,2,1])


with col2:


    st.markdown(
    '<div class="login-box">',
    unsafe_allow_html=True
    )


    st.subheader("🔐 Admin Login")


    username = st.text_input(
        "Username"
    )


    password = st.text_input(
        "Password",
        type="password"
    )



    login = st.button(
        "LOGIN"
    )



    if login:


        with st.spinner("Checking Login..."):

            time.sleep(1)



        if username=="admin" and password=="admin123":


            st.session_state.logged_in=True


            st.success(
                "Login Successful"
            )


            st.rerun()


        else:


            st.error(
                "Invalid Username or Password"
            )



    st.markdown(
    '</div>',
    unsafe_allow_html=True
    )




# After Login

if st.session_state.logged_in:


    with st.sidebar:

        menu = st.radio(
            "Navigation",
            [
                "📊 Dashboard",
                "👤 Customer Registration",
                "🤖 Loan Prediction",
                "📄 Reports",
                "🚪 Logout"
            ]
        )


    if menu=="📊 Dashboard":

        st.title("📊 Loan Default Risk Dashboard")



        st.write(
            "AI Powered Banking Risk Monitoring System"
        )


        st.markdown("---")


        # -------- KPI CARDS -------- #

        c1,c2,c3,c4 = st.columns(4)


        with c1:

            st.metric(
                "👥 Total Customers",
                "250",
                "+15"
            )


        with c2:

            st.metric(
                "📄 Loan Applications",
                "180",
                "+10"
            )


        with c3:

            st.metric(
                "✅ Approved Loans",
                "120",
                "+8"
            )


        with c4:

            st.metric(
                "⚠ High Risk Cases",
                "30",
                "-3"
            )



        st.markdown("---")



        # -------- CHART SECTION -------- #

        left,right = st.columns(2)



        with left:


            risk_data = pd.DataFrame({

                "Risk Level":[
                    "Low Risk",
                    "Medium Risk",
                    "High Risk"
                ],

                "Customer Count":[
                    120,
                    70,
                    30
                ]

            })


            pie_chart = px.pie(

                risk_data,

                names="Risk Level",

                values="Customer Count",

                title="Loan Risk Distribution"

            )


            st.plotly_chart(

                pie_chart,

                use_container_width=True

            )



        with right:


            loan_data = pd.DataFrame({

                "Month":[
                    "Jan",
                    "Feb",
                    "Mar",
                    "Apr",
                    "May",
                    "Jun"
                ],

                "Applications":[
                    20,
                    35,
                    45,
                    30,
                    60,
                    50
                ]

            })


            bar_chart = px.bar(

                loan_data,

                x="Month",

                y="Applications",

                title="Monthly Loan Applications"

            )


            st.plotly_chart(

                bar_chart,

                use_container_width=True

            )



        st.markdown("---")



        # -------- CUSTOMER TABLE -------- #

        st.subheader(
            "📋 Recent Customer Activities"
        )


        customer_data = pd.DataFrame({

            "Customer Name":[
                "Selva kumar",
                "Ruban",
                "Balaji",
                "Karthik"
            ],

            "Loan Status":[
                "Approved",
                "Pending",
                "Rejected",
                "Approved"
            ],

            "Risk Level":[
                "Low",
                "Medium",
                "High",
                "Low"
            ]

        })


        st.dataframe(

            customer_data,

            use_container_width=True

        )



        st.markdown("---")



        # -------- SUMMARY -------- #

        st.subheader(
            "📈 Banking Performance"
        )


        a,b,c = st.columns(3)



        with a:

            st.info(
                """
                Loan Approval Rate

                82%
                """
            )


        with b:

            st.success(
                """
                Customer Satisfaction

                94%
                """
            )


        with c:

            st.warning(
                """
                Recovery Rate

                89%
                """
            )



        st.markdown("---")


        st.caption(
            "🏦 Loan Default Risk Prediction Platform | AI Banking System"
        )

# ==============================
# LOAN APPLICATION FORM
# ==============================

st.markdown("---")

st.subheader("📝 Loan Application Form")


with st.form("loan_form"):


    customer_name = st.text_input(
        "👤 Customer Name"
    )


    col1,col2 = st.columns(2)



    with col1:


        age = st.number_input(
            "🎂 Age",
            min_value=18,
            max_value=100,
            value=25
        )


        gender = st.selectbox(
            "🚻 Gender",
            [
                "Male",
                "Female"
            ]
        )


        annual_income = st.number_input(
            "💰 Annual Income",
            min_value=0,
            value=500000
        )


        loan_amount = st.number_input(
            "🏦 Loan Amount",
            min_value=0,
            value=300000
        )


        loan_term = st.selectbox(
            "📅 Loan Term",
            [
                12,
                24,
                36,
                48,
                60
            ]
        )



    with col2:


        marital_status = st.selectbox(
            "💍 Marital Status",
            [
                "Single",
                "Married"
            ]
        )


        education = st.selectbox(
            "🎓 Education",
            [
                "Graduate",
                "Not Graduate"
            ]
        )


        employment = st.selectbox(
            "💼 Employment Type",
            [
                "Salaried",
                "Self Employed",
                "Business"
            ]
        )


        credit_score = st.number_input(
            "📊 Credit Score",
            min_value=300,
            max_value=900,
            value=700
        )


        existing_loans = st.number_input(
            "💳 Existing Loans",
            min_value=0,
            value=0
        )



    submit = st.form_submit_button(
        "🔍 Predict Loan Risk"
    )



if submit:


    st.success(
        "✅ Customer Details Submitted Successfully"
    )


    st.write(
        "### Customer Details"
    )


    st.write(
        "👤 Name :",customer_name
    )


    st.write(
        "🎂 Age :",age
    )


    st.write(
        "🚻 Gender :",gender
    )


    st.write(
        "💍 Marital Status :",marital_status
    )


    st.write(
        "🎓 Education :",education
    )


    st.write(
        "💼 Employment :",employment
    )


    st.write(
        "💰 Annual Income :",annual_income
    )


    st.write(
        "🏦 Loan Amount :",loan_amount
    )


    st.write(
        "📅 Loan Term :",loan_term
    )


    st.write(
        "📊 Credit Score :",credit_score
    )


    st.write(
        "💳 Existing Loans :",existing_loans
    )

    # ==============================
# AI LOAN PREDICTION
# ==============================


if submit:


    st.markdown("---")


    st.subheader(
        "🤖 AI Loan Risk Prediction Result"
    )


    try:


        model = pickle.load(
            open(
                "loan_model.pkl",
                "rb"
            )
        )



        input_data = pd.DataFrame([{


            "Age": age,

            "Income": annual_income,

            "LoanAmount": loan_amount,

            "CreditScore": credit_score,

            "MonthsEmployed": 12,

            "NumCreditLines": existing_loans,

            "InterestRate": 10,

            "LoanTerm": loan_term,

            "DTIRatio": 0.5,


            "HasMortgage":0,

            "HasDependents":0,

            "HasCoSigner":0,


            "Education_High School":0,

            "Education_Master's":0,

            "Education_PhD":0,


            "EmploymentType_Part-time":0,

            "EmploymentType_Self-employed":0,

            "EmploymentType_Unemployed":0,


            "MaritalStatus_Married":
            1 if marital_status=="Married" else 0,


            "MaritalStatus_Single":
            1 if marital_status=="Single" else 0,


            "LoanPurpose_Business":0,

            "LoanPurpose_Education":0,

            "LoanPurpose_Home":0,

            "LoanPurpose_Other":1


        }])



        prediction = model.predict(
            input_data
        )



        if prediction[0] == 1:


            st.error(
                "🔴 HIGH RISK - Loan Default Possible"
            )


        else:


            st.success(
                "🟢 LOW RISK - Loan Repayment Likely"
            )



    except Exception as e:


        st.error(
            "❌ Model Loading Error"
        )


        st.write(e)

        # ==============================
# CHARTS & ANALYTICS
# ==============================

st.markdown("---")

st.subheader("📊 Executive Risk Analytics")


risk_data = {
    "Low Risk":980,
    "High Risk":270
}


col1,col2 = st.columns(2)



with col1:


    fig, ax = plt.subplots(
        figsize=(3,3)
    )


    ax.pie(
        risk_data.values(),
        labels=risk_data.keys(),
        autopct="%1.1f%%"
    )


    ax.set_title(
        "Loan Risk Distribution"
    )


    st.pyplot(
        fig,
        use_container_width=False
    )




with col2:


    fig2, ax2 = plt.subplots(
        figsize=(4,3)
    )


    ax2.bar(
        risk_data.keys(),
        risk_data.values()
    )


    ax2.set_title(
        "Customer Risk Overview"
    )


    ax2.set_xlabel(
        "Risk Category"
    )


    ax2.set_ylabel(
        "Customers"
    )


    st.pyplot(
        fig2,
        use_container_width=False
    )



# Current Prediction Chart

if submit:


    st.markdown("---")


    st.subheader(
        "🤖 Current Customer Prediction"
    )


    if prediction[0]==1:


        result_data={
            "High Risk":1,
            "Low Risk":0
        }


    else:


        result_data={
            "High Risk":0,
            "Low Risk":1
        }



    fig3,ax3=plt.subplots(
        figsize=(4,3)
    )


    ax3.bar(
        result_data.keys(),
        result_data.values()
    )


    ax3.set_title(
        "AI Prediction Result"
    )


    st.pyplot(
        fig3,
        use_container_width=False
    )

# ==============================
# PDF REPORT DOWNLOAD
# ==============================


def generate_pdf():


    buffer = BytesIO()


    pdf = canvas.Canvas(
        buffer
    )


    pdf.setFont(
        "Helvetica-Bold",
        18
    )


    pdf.drawString(
        100,
        800,
        "Loan Default Risk Prediction Report"
    )



    pdf.setFont(
        "Helvetica",
        12
    )



    pdf.drawString(
        100,
        750,
        "Customer Details"
    )



    pdf.drawString(
        100,
        720,
        f"Customer Name : {customer_name}"
    )


    pdf.drawString(
        100,
        700,
        f"Age : {age}"
    )


    pdf.drawString(
        100,
        680,
        f"Annual Income : {annual_income}"
    )


    pdf.drawString(
        100,
        660,
        f"Loan Amount : {loan_amount}"
    )


    pdf.drawString(
        100,
        640,
        f"Credit Score : {credit_score}"
    )


    pdf.drawString(
        100,
        620,
        f"Loan Term : {loan_term}"
    )



    pdf.drawString(
        100,
        570,
        "AI Prediction Result"
    )



    if prediction[0] == 1:

        result = "HIGH RISK - Loan Default Possible"

    else:

        result = "LOW RISK - Loan Repayment Likely"



    pdf.drawString(
        100,
        540,
        result
    )



    pdf.drawString(
        100,
        480,
        "Generated by AI Powered Loan Default Risk Prediction Platform"
    )


    pdf.drawString(
        100,
        460,
        "Banking Risk Analysis System"
    )



    pdf.save()



    buffer.seek(0)


    return buffer





# Download Button


if submit:


    pdf_file = generate_pdf()



    st.download_button(

        label="📄 Download Prediction Report",

        data=pdf_file,

        file_name="Loan_Default_Risk_Report.pdf",

        mime="application/pdf"

    )