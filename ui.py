import customtkinter as ctk
import requests

# Atur tema
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class CareerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Career Satisfaction Predictor")
        self.geometry("600x700")

        # Daftar fitur input (harus sama dengan selected_features)
        self.input_labels = ['Age', 'Gender_Female', 'Gender_Male', 'High_School_GPA', 'SAT_Score',
                             'University_Ranking', 'University_GPA', 'Field_of_Study_Engineering', 
                             'Internships_Completed', 'Projects_Completed']  # Contoh top 10 fitur
        self.entries = {}

        self.grid_columnconfigure(1, weight=1)

        # Judul
        self.label_title = ctk.CTkLabel(self, text="Career Satisfaction Predictor", font=ctk.CTkFont(size=20, weight="bold"))
        self.label_title.grid(row=0, column=0, columnspan=2, padx=20, pady=20)

        # Form Input
        for i, label_text in enumerate(self.input_labels):
            lbl = ctk.CTkLabel(self, text=f"{label_text}:")
            lbl.grid(row=i+1, column=0, padx=20, pady=5, sticky="w")

            entry = ctk.CTkEntry(self, placeholder_text=f"Input {label_text}")
            entry.insert(0, "0.0")
            entry.grid(row=i+1, column=1, padx=20, pady=5, sticky="ew")
            self.entries[label_text] = entry

        # Tombol Submit
        self.submit_btn = ctk.CTkButton(self, text="Predict Career Satisfaction", command=self.send_data)
        self.submit_btn.grid(row=len(self.input_labels)+1, column=0, columnspan=2, padx=20, pady=20)

        # Area Output
        self.output_text = ctk.CTkTextbox(self, height=150)
        self.output_text.grid(row=len(self.input_labels)+2, column=0, columnspan=2, padx=20, pady=10, sticky="nsew")

    def send_data(self):
        x_new_list = []
        try:
            for label in self.input_labels:
                val = float(self.entries[label].get())
                x_new_list.append(val)
        except ValueError:
            self.show_result("Error: Semua input harus berupa angka!")
            return

        payload = {"data": [x_new_list]}
        api_url = "http://localhost:8080/predict"

        self.show_result("Mengirim data ke server...")

        try:
            response = requests.post(api_url, json=payload, timeout=5)
            if response.status_code == 200:
                res_data = response.json()[0]
                result_str = f"--- HASIL PREDIKSI ---\nCareer Satisfaction: {res_data['Career_Satisfaction']}"
                self.show_result(result_str)
            else:
                self.show_result(f"Gagal! Server merespon: {response.status_code}")

        except requests.exceptions.ConnectionError:
            self.show_result("Error: Server tidak aktif! Jalankan api.py dulu.")
        except Exception as e:
            self.show_result(f"Terjadi kesalahan: {str(e)}")

    def show_result(self, message):
        self.output_text.delete("0.0", "end")
        self.output_text.insert("0.0", message)

if __name__ == "__main__":
    app = CareerApp()
    app.mainloop()
