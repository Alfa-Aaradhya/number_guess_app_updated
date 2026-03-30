from flask import Flask, jsonify, request
import random

app = Flask(__name__)

@app.route('/guess', methods=['POST'])
def guess_number():
    data = request.json
    user_guess = data.get('number')
    correct_number = random.randint(1, 1000)
    
    if user_guess == correct_number:
        return jsonify({'result': 'Correct!'}), 200
    else:
        return jsonify({'result': 'Try again!', 'correct_number': correct_number}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)