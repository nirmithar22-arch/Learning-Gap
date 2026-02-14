from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os
from datetime import datetime
from werkzeug.utils import secure_filename
from model import load_model, predict_risk

app = Flask(__name__)

# Folder to store uploaded files
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Allowed file types
ALLOWED_EXTENSIONS = {'pdf', 'txt', 'doc', 'docx'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.',1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

# Teacher Upload
@app.route('/teacher', methods=['GET','POST'])
def teacher():
    message = None
    message_type = None
    
    if request.method == 'POST':
        class_name = request.form.get('class_name', '').strip()
        subject = request.form.get('subject', '').strip()
        date = request.form.get('date', '')
        content = request.form.get('content', '').strip()
        file = request.files.get('file')

        # Validate inputs
        if not class_name or not subject or not date:
            message = "Please fill in all required fields (Class, Subject, Date)"
            message_type = "error"
        elif not content and not file:
            message = "Please either write notes or upload a file"
            message_type = "error"
        else:
            try:
                # Create folder for class/subject/date
                folder_path = os.path.join(app.config['UPLOAD_FOLDER'], class_name, subject, date)
                os.makedirs(folder_path, exist_ok=True)

                # Save content as text file if content is written
                if content:
                    with open(os.path.join(folder_path, 'notes.txt'), 'w', encoding='utf-8') as f:
                        f.write(content)

                # Save uploaded file
                if file and file.filename:
                    if allowed_file(file.filename):
                        filename = secure_filename(file.filename)
                        file.save(os.path.join(folder_path, filename))
                    else:
                        message = "File type not allowed. Please use: PDF, TXT, DOC, DOCX"
                        message_type = "error"
                        return render_template('teacher.html', message=message, message_type=message_type)

                message = "✓ Content uploaded successfully!"
                message_type = "success"
            except Exception as e:
                message = f"Error uploading content: {str(e)}"
                message_type = "error"

    return render_template('teacher.html', message=message, message_type=message_type)

# Student View
@app.route('/student', methods=['GET','POST'])
def student():
    content_list = []
    if request.method == 'POST':
        class_name = request.form['class_name']
        subject = request.form['subject']

        folder_path = os.path.join(app.config['UPLOAD_FOLDER'], class_name, subject)
        if os.path.exists(folder_path):
            for date_folder in sorted(os.listdir(folder_path)):
                date_path = os.path.join(folder_path, date_folder)
                try:
                    files = os.listdir(date_path)
                except Exception:
                    continue

                files_list = []
                for f in files:
                    # Build a relative path from the uploads root and normalize to forward slashes
                    rel_path = os.path.join(class_name, subject, date_folder, f).replace('\\', '/')
                    files_list.append({'name': f, 'path': rel_path})

                content_list.append({'date': date_folder, 'files': files_list})
        else:
            content_list = []

    return render_template('student.html', content_list=content_list)

# Student Risk Prediction
@app.route('/risk-prediction', methods=['GET', 'POST'])
def risk_prediction():
    prediction = None
    risk_info = None
    message = None
    message_type = None
    
    if request.method == 'POST':
        try:
            # Get form data
            student_name = request.form.get('student_name', '').strip()
            class_name = request.form.get('class_name', '').strip()
            days_absent = float(request.form.get('days_absent', 0))
            missed_topics = float(request.form.get('missed_topics', 0))
            avg_marks = float(request.form.get('avg_marks', 0))
            difficulty_score = float(request.form.get('difficulty_score', 0))
            
            # Validate inputs
            if not student_name or not class_name:
                message = "Please provide student name and class"
                message_type = "error"
            elif days_absent < 0 or missed_topics < 0 or avg_marks < 0 or difficulty_score < 0:
                message = "Please enter valid non-negative values"
                message_type = "error"
            else:
                # Load model and make prediction
                model = load_model()
                data = [days_absent, missed_topics, avg_marks, difficulty_score]
                prediction = predict_risk(model, data)
                
                # Get risk level color and recommendations
                risk_level = prediction.split()[0].lower()
                if risk_level == "low":
                    risk_info = {
                        "color": "#28a745",
                        "message": "Student is performing well. Continue regular monitoring.",
                        "recommendations": [
                            "Maintain current study habits",
                            "Encourage peer mentoring",
                            "Provide advanced materials"
                        ]
                    }
                elif risk_level == "medium":
                    risk_info = {
                        "color": "#ffc107",
                        "message": "Student needs some attention. Intervention recommended.",
                        "recommendations": [
                            "Schedule one-on-one sessions",
                            "Provide additional practice materials",
                            "Encourage group study sessions",
                            "Monitor attendance closely"
                        ]
                    }
                else:  # High Risk
                    risk_info = {
                        "color": "#dc3545",
                        "message": "Student requires immediate intervention. Action needed.",
                        "recommendations": [
                            "Urgent parent/guardian communication",
                            "Assign a mentor or tutor",
                            "Create personalized study plan",
                            "Daily progress tracking",
                            "Consider counseling services"
                        ]
                    }
                message = f"Prediction generated for {student_name}"
                message_type = "success"
        except ValueError:
            message = "Please enter valid numeric values"
            message_type = "error"
        except Exception as e:
            message = f"Error: {str(e)}"
            message_type = "error"
    
    return render_template('risk_prediction.html', 
                         prediction=prediction, 
                         risk_info=risk_info,
                         message=message, 
                         message_type=message_type)


@app.route('/download/<path:filepath>')
def download_file(filepath):
    try:
        directory = os.path.dirname(os.path.join(app.config['UPLOAD_FOLDER'], filepath))
        filename = os.path.basename(filepath)
        return send_from_directory(directory, filename, as_attachment=True)
    except Exception as e:
        return f"Error downloading file: {str(e)}", 404

# Helper function to get available classes and subjects
def get_available_classes_subjects():
    classes = {}
    if os.path.exists(app.config['UPLOAD_FOLDER']):
        for class_name in os.listdir(app.config['UPLOAD_FOLDER']):
            class_path = os.path.join(app.config['UPLOAD_FOLDER'], class_name)
            if os.path.isdir(class_path):
                subjects = [s for s in os.listdir(class_path) if os.path.isdir(os.path.join(class_path, s))]
                classes[class_name] = subjects
    return classes

if __name__ == '__main__':
    app.run(debug=True)
