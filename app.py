from flask import Flask, render_template, request
import pytesseract
from PIL import Image
import os
from pdf2image import convert_from_path

app = Flask(__name__)

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def index():
    text = ""

    if request.method == 'POST':
        file = request.files['file']

        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            # 📸 If image
            if file.filename.endswith(('.png', '.jpg', '.jpeg')):
                img = Image.open(filepath)
                text = pytesseract.image_to_string(img)

            # 📄 If PDF
            elif file.filename.endswith('.pdf'):
                images = convert_from_path(filepath)

                for img in images:
                    text += pytesseract.image_to_string(img)

    return render_template('index.html', text=text)

if __name__ == '__main__':
    app.run(debug=True)