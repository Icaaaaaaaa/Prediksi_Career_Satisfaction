from flask import Flask, render_template, request
import pandas as pd
import joblib
import os

app = Flask(__name__, template_folder=os.path.dirname(os.path.abspath(__file__)))

model = joblib.load('model/rf_wlb_best.pkl')
scaler = joblib.load('model/scaler_wlb.pkl')
selected_features = joblib.load('model/selected_features.pkl')
feature_columns = joblib.load('model/feature_columns.pkl')

# Fitur numerik
numeric_features = [
    'High_School_GPA', 'SAT_Score', 'University_Ranking', 'University_GPA',
    'Internships_Completed', 'Projects_Completed', 'Certifications',
    'Soft_Skills_Score', 'Networking_Score', 'Job_Offers', 'Starting_Salary',
    'Years_to_Promotion', 'Work_Life_Balance'
]

# Opsi kategori
field_options = ['Business', 'Computer Science', 'Engineering', 'Law', 'Mathematics', 'Medicine']
job_level_options = ['Entry', 'Mid', 'Senior', 'Executive'] 
entrepreneurship_options = ['Yes', 'No']

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        input_data = {}

        # Ambil input numerik
        for col in numeric_features:
            input_data[col] = float(request.form.get(col, 0))

        # Ambil input kategori dan convert ke one-hot HANYA yang ada di selected_features
        # Current Job Level - hanya Mid, Senior, Executive (sesuai yang di-fit)
        job_level = request.form.get('Current_Job_Level', 'Mid')
        # Hanya tambah Current_Job_Level_Mid jika ada di selected_features
        if 'Current_Job_Level_Mid' in selected_features:
            input_data['Current_Job_Level_Mid'] = 1 if job_level == 'Mid' else 0

        # Entrepreneurship
        if 'Entrepreneurship_Yes' in selected_features:
            entrepreneurship = request.form.get('Entrepreneurship', 'No')
            input_data['Entrepreneurship_Yes'] = 1 if entrepreneurship == 'Yes' else 0

        # Buat DataFrame dengan urutan sesuai selected_features
        df = pd.DataFrame([input_data])
        df = df[selected_features]  # Pastikan urutan dan fitur sesuai dengan scaler

        # Scale dan predict
        df_scaled = scaler.transform(df)
        prediction = model.predict(df_scaled)[0]

    return render_template(
        "index.html",
        prediction=prediction,
        numeric_features=numeric_features,
        field_options=field_options,
        job_level_options=job_level_options,
        entrepreneurship_options=entrepreneurship_options    )

if __name__ == "__main__":
    app.run(debug=True)