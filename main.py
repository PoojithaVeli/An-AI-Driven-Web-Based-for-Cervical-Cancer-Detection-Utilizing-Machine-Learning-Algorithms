from flask import Flask, render_template, request, redirect, url_for, flash
import predict as p1
app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Simulated user database (replace with a real database in production)
users = {}

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        if fun.authenticate_user(email, password):
            fun.set_mail(email)
            fun.insert_login_time(fun.getmail())
            return render_template('home.html')
        else:
            temp=[]
            response = 'Email or Password  not correct try again'
            temp.append(('error', response)) 
            return render_template('login.html', messages=temp)
  
    fun.set_mail("")
    
    return render_template('login.html')


@app.route('/logout', methods=['GET'])
def logout():
    # Replace 'user_email' with the actual email from session or request
     # e.g., ?email=jane.doe@example.com
    fun.update_logout_time(fun.getmail() )
    fun.set_mail("")
    # Redirect to index.html
    return render_template('login.html')



import fun
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        name = request.form['name']
        country = request.form['country']

        # Validate and create account 
        temp = []
        response = fun.add_user(email, password, country, name, "reg.csv")
        print(response)

        # Check if the response indicates the user was added successfully or already exists
        if response == 'User already exists in the CSV file.':
            response = 'User already exists Please Login'
            temp.append(('error', response))  # Add error message if user exists
            return render_template('signup.html', messages=temp)
        elif response == 'User added successfully.':
            temp.append(('success', response))  # Add success message if user added

            # Add the user to the users dictionary (assuming you want to save them)
            users[email] = password
            print(f"New User - Email: {email}, Password: {password}, Country: {country}, Name: {name}")

            flash('Account created successfully! Please log in.', 'success')
            return render_template('login.html', messages=temp)  # Pass the messages to login page

    return render_template('signup.html')

import numpy as np

@app.route('/home')
def welcome():
    fun.update_last_click_time(fun.getmail())
    return render_template('home.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    fun.update_last_click_time(fun.getmail())
    if request.method == 'POST':
        # Retrieve form data
        email=fun.getmail()
        name = request.form.get('name')
        age = request.form.get('age')
        num_partners = request.form.get('num_partners')
        first_intercourse = request.form.get('first_intercourse')
        smokes = request.form.get('smokes')
        packs_per_year = request.form.get('packs_per_year')
        hormonal_contraceptives = request.form.get('hormonal_contraceptives')
        contraceptives_years = request.form.get('contraceptives_years')
        num_pregnancies = request.form.get('num_pregnancies')
        stds = request.form.get('stds')
        stds_hpv = request.form.get('stds_hpv')
        stds_diagnosis = request.form.get('stds_diagnosis')
        dx_cin = request.form.get('dx_cin')
        dx_hpv = request.form.get('dx_hpv')
        schiller = request.form.get('schiller')
        print("Form Data Received:")
        print(f"Name: {name}")
        print(f"Age: {age}")
        print(f"Number of Sexual Partners: {num_partners}")
        print(f"First Intercourse Age: {first_intercourse}")
        print(f"Smokes: {smokes}")
        print(f"Packs per Year: {packs_per_year}")
        print(f"Hormonal Contraceptives: {hormonal_contraceptives}")
        print(f"Contraceptives Years: {contraceptives_years}")
        print(f"Number of Pregnancies: {num_pregnancies}")
        print(f"STDs History: {stds}")
        print(f"HPV History: {stds_hpv}")
        print(f"STD Diagnoses: {stds_diagnosis}")
        print(f"CIN Diagnosis: {dx_cin}")
        print(f"HPV Diagnosis: {dx_hpv}")
        print(f"Schiller Test Results: {schiller}")
        # Here you can use the input data for prediction or other operations
        # For example, if you have a model:
        # prediction = model.predict(...)

        # Just a placeholder response for now
        #prediction_result = f"Predicted result for {name} with age {age}: [Insert Prediction Here]"
        prediction_result=p1.predict_cancer_outcome(
            age, num_partners, first_intercourse, num_pregnancies, smokes,
            packs_per_year, hormonal_contraceptives, contraceptives_years, stds,
            stds_hpv, stds_diagnosis, dx_cin, dx_hpv, schiller
        )
        d=fun.insert_data_to_csv(email, name, age, num_partners, first_intercourse, num_pregnancies,
                       smokes, packs_per_year, hormonal_contraceptives, contraceptives_years,
                       stds, stds_hpv, stds_diagnosis, dx_cin, dx_hpv, schiller,p1.evaluate_safety(prediction_result))
        prediction_result = {k: int(v) for k, v in prediction_result.items()}


        return render_template('predict.html', results=prediction_result,name=name,r1=p1.evaluate_safety(prediction_result))
    return render_template('predict.html')

@app.route('/history', methods=['GET'])
def user_history():
    email=fun.getmail()
    fun.update_last_click_time(fun.getmail())
    user_data = fun.get_user_history(email)
    print(user_data)
    if user_data:
        return render_template('history.html', user_data=user_data)
    else:
        return render_template('history.html', user_data=user_data)

# Activity Route
@app.route('/activity')
def activity():
    email=fun.getmail()
    fun.update_last_click_time(fun.getmail())
    user_activity = fun.get_user_activity(email)
    return render_template('activity.html', user_activity=user_activity, email=email)
if __name__ == '__main__':
    app.run(debug=True)
