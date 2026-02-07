🚨 Violence Detection System (Flask + Deep Learning)

A web-based application that detects violent activity in videos using a trained deep learning model and provides the result through a simple Flask web interface.

--------------------------------------------------------------------------------------------------------------
📌 Project Overview

This project allows users to upload a video file.
The system extracts video frames, preprocesses them, and passes them to a trained deep learning model to determine whether the video contains violent activity.

The final output is displayed as:

Violent / Non-Violent

Violence percentage

-------------------------------------------------------------------------------------------------------------
🛠 Tech Stack

Programming Language: Python

Web Framework: Flask

Deep Learning: TensorFlow, Keras

Video Processing: OpenCV

Numerical Computing: NumPy

Frontend: HTML, CSS (Jinja2 templates)

-------------------------------------------------------------------------------------------------------------
✨ Features

Upload video files through web UI

Automatic frame extraction from videos

Deep learning–based violence detection

Violence percentage calculation

Clear classification result (Violent / Non-Violent)

-----------------------------------------------------------------------------------------------------------
🗂 Project Structure
violence-detection-flask/
│── app.py
│── convert.py
│── requirements.txt
│── templates/
│   └── index.html
│── static/
│   └── uploads/
│── .gitignore
│── README.md

-----------------------------------------------------------------------------------------------------------
▶ How to Run the Project
1️⃣ Clone the repository
git clone https://github.com/your-username/violence-detection-flask.git
cd violence-detection-flask

2️⃣ Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the Flask application
python app.py

5️⃣ Open browser
http://127.0.0.1:5000/

------------------------------------------------------------------------------------------------------------
🧠 Deep Learning Model

The trained model is saved in .h5 format

Due to GitHub file size limitations, the model file is not included in the repository

The model must be placed in the project root directory before running the application

-----------------------------------------------------------------------------------------------------------
⚠ Important Notes

Uploaded videos are stored temporarily in static/uploads/

Large files such as trained models and uploaded videos are excluded using .gitignore

The application runs in debug mode for development purposes


-------------------------------------------------------------------------------------------------------------
🚀 Future Enhancements

Real-time violence detection using live camera feed

Model optimization for faster prediction

Cloud deployment (AWS / Render / Railway)

User authentication and history tracking

--------------------------------------------------------------------------------------------------------------
👤 Author

Harshdeep Patil
CS-SKNCOE | AI & Deep Learning Project

--------------------------------------------------------------------------------------------------------------
📄 License

This project is created for educational and academic purposes.
