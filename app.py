from flask import Flask, render_template, request, session, redirect, url_for, jsonify
import face_recognition
import cv2
import numpy as np
import base64
from io import BytesIO
from PIL import Image
import os

app = Flask(__name__)
app.secret_key = 'ma_cle'  

# Charger et encoder le visage connu 
known_image_path = 'images/known_face.jpg'
if os.path.exists(known_image_path):
    known_image = face_recognition.load_image_file(known_image_path)
    known_encoding = face_recognition.face_encodings(known_image)[0]
else:
    raise FileNotFoundError("Fournissez images/known_face.jpg avec votre visage réel.")

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'secret':  
            session['logged'] = True
            return redirect(url_for('facial'))
        else:
            return render_template('login.html', error='Identifiants invalides')
    return render_template('login.html')

@app.route('/facial')
def facial():
    if not session.get('logged'):
        return redirect(url_for('login'))
    return render_template('facial.html')

@app.route('/recognize', methods=['POST'])
def recognize():
    if not session.get('logged'):
        return jsonify({'success': False, 'message': 'Non connecté'}), 401

    # Recevoir image base64 de la caméra 
    data = request.json['image']
    # Décoder base64
    image_data = base64.b64decode(data.split(',')[1])
    image = Image.open(BytesIO(image_data))
    image_np = np.array(image)

    # Encoder le visage capturé 
    face_locations = face_recognition.face_locations(image_np)
    if not face_locations:
        return jsonify({'success': False, 'message': 'Aucun visage détecté'})

    face_encodings = face_recognition.face_encodings(image_np, face_locations)
    if len(face_encodings) == 0:
        return jsonify({'success': False, 'message': 'Erreur encodage'})

    # Comparer (réel, seuil 0.6)
    matches = face_recognition.compare_faces([known_encoding], face_encodings[0], tolerance=0.6)
    if matches[0]:
        session['authenticated'] = True
        return jsonify({'success': True})
    else:
        return jsonify({'success': False, 'message': 'Visage non reconnu'})

@app.route('/welcome')
def welcome():
    if not (session.get('logged') and session.get('authenticated')):
        return redirect(url_for('login'))
    return render_template('welcome.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
