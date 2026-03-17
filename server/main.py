from flask import Flask, jsonify, request
from flask_cors import CORS, cross_origin
import summary as s
import os
import pdfplumber


app = Flask(__name__)
cors = CORS(app)
app.config['CORS_HEADERS'] = 'Content-Type'




@app.route('/')
def Server():
    return jsonify({"message":"Server is running"})

@app.route('/summary', methods=['POST'])
@cross_origin()
def summary():
    text=request.get_json()
    # print(text['txtToSummarize'])
    result={
        "summary": s.summery(text['txtToSummarize']),
    }
    return jsonify(result)


# get pdf 
# UPLOAD_FOLDER = 'uploads'
# if not os.path.exists(UPLOAD_FOLDER):
#     os.makedirs(UPLOAD_FOLDER)


@app.route('/pdfSummary', methods=['POST'])
def saveData():
    if 'file' not in request.files:
        return jsonify({"error":"No selected file"}), 400
    file = request.files['file']

    #checking if the file is a PDF
    if file.filename == '':
        return jsonify({"msg":"No selected file"}), 400
    
    if file and file.filename.endswith('.pdf'):
        text=""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text+=page.extract_text()+"\n"
        # file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        # file.save(file_path)
        result={
        "summary": s.summery(text),
        }
        return jsonify(result), 200
    else:
        return jsonify({"msg":"Only PDF files are allowed"}), 400


if __name__ == "__main__":
    app.run(debug=True)
    # app.run(host='localhost', port=5000)