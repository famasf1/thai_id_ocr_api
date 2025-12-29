from flask import Flask, jsonify, request
from core.extract_thai_id import ExtractThaiIdService, check_tesseract
app = Flask(__name__)

@app.route('/get_thai_id', methods=['POST'])
def get_thai_id():
    if 'file' not in request.files:
        raise Exception("No file part")

    file = request.files['file']
    extractThaiIdService = ExtractThaiIdService(file)
    result = extractThaiIdService.reading_card_to_json()
    return result

@app.route('/', methods=['GET'])
def test():
    return check_tesseract()