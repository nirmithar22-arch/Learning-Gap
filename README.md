# Learning Gap Connectivity System

A Flask-based web application for managing educational resources and bridging learning gaps between teachers and students.

## Features

✨ **Teacher Upload Portal**
- Upload lesson notes and materials
- Organize content by Class, Subject, and Date
- Support for multiple file formats (PDF, TXT, DOC, DOCX)
- Write notes directly in the application

🎓 **Student Learning Portal**
- Browse materials by Class and Subject
- View content grouped by date
- Download files easily
- Simple and intuitive interface

📁 **Organized File Structure**
- Automatic folder creation: `uploads/<class>/<subject>/<date>/`
- All uploaded files stored locally

## System Requirements

- Python 3.7 or higher
- Flask 2.3.2+
- Werkzeug 2.3.6+

## Installation & Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd learning-gap-ml
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Run the Flask app:**
   ```bash
   python app.py
   ```

2. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```

3. **Start using the application:**
   - Click "Teacher Upload" to upload materials
   - Click "Student View" to access learning materials

## Project Structure

```
learning-gap-ml/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── index.html        # Home page
│   ├── teacher.html      # Teacher upload page
│   └── student.html      # Student view page
├── static/               # Static files
│   └── style.css         # CSS styling
└── uploads/              # Uploaded files storage (auto-created)
    └── <class>/
        └── <subject>/
            └── <date>/
                └── [uploaded files]
```

## How to Use

### For Teachers

1. Navigate to the Teacher Upload page
2. Fill in:
   - **Class Name**: e.g., "Class 10A"
   - **Subject**: e.g., "Mathematics"
   - **Date**: Select the date for the material
   - **Notes**: Write lesson notes (optional)
   - **File**: Upload a document (optional)
3. Click "Upload Content"
4. Confirm the success message

### For Students

1. Navigate to the Student View page
2. Enter:
   - **Class Name**: Your class name
   - **Subject**: Subject you want to access
3. Click "Search Materials"
4. View all available materials organized by date
5. Click on any file to download

## Supported File Types

- 📄 PDF (.pdf)
- 📝 Text (.txt)
- 📋 Word (.doc, .docx)

## File Validation

- Files are validated by extension
- Only allowed file types can be uploaded
- File names are sanitized for security

## Folder Organization

All uploaded content is automatically organized in the following structure:

```
uploads/
└── Class 10A/
    └── Mathematics/
        ├── 2024-01-15/
        │   ├── notes.txt
        │   ├── chapter1.pdf
        │   └── solutions.docx
        └── 2024-01-22/
            ├── notes.txt
            └── practice_problems.pdf
```

## Notes

- No database required - all files stored locally
- File uploads are limited by your server configuration
- Change `debug=True` to `debug=False` in `app.py` for production use
- Consider implementing user authentication for production deployment

## Troubleshooting

**Port already in use:**
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

**File not uploading:**
- Check the file format (allowed: PDF, TXT, DOC, DOCX)
- Check file size
- Ensure `uploads/` folder exists and is writable

**Files not showing up:**
- Verify class name and subject spelling (case-sensitive)
- Check that files are in the correct folder structure

## Future Enhancements

- User authentication and authorization
- Database integration for metadata
- Search functionality
- File preview capabilities
- User profiles and management
- Notifications system
- Analytics dashboard

## License

This project is open source and available for educational use.

## Support

For issues or questions, please refer to the Flask documentation:
- Flask: https://flask.palletsprojects.com/
- Werkzeug: https://werkzeug.palletsprojects.com/
