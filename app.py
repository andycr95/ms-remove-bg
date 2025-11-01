from flask import Flask, request, send_file, render_template, jsonify
from werkzeug.utils import secure_filename
import os
from io import BytesIO
from PIL import Image
from src.rm_bg.core import remove_background
import tempfile

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/remove-background', methods=['POST'])
def remove_bg():
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400
    
    file = request.files['image']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, JPEG, GIF, BMP, WEBP'}), 400
    
    try:
        # Create temporary files for input and output
        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_input:
            file.save(tmp_input.name)
            input_path = tmp_input.name
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_output:
            output_path = tmp_output.name
        
        # Process the image
        remove_background(input_path, output_path)
        
        # Read the output image into memory
        with open(output_path, 'rb') as f:
            img_bytes = BytesIO(f.read())
        
        # Clean up temporary files
        os.unlink(input_path)
        os.unlink(output_path)
        
        img_bytes.seek(0)
        return send_file(
            img_bytes,
            mimetype='image/png',
            as_attachment=False,
            download_name='background_removed.png'
        )
    
    except Exception as e:
        return jsonify({'error': f'Processing failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
