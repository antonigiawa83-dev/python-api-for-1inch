from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])

def welcome():


    return jsonify({


        "status": "success",
        "message": "Backend 1inch API Berjalan dengan Flask!",
        "author": "Antoni Giawa"


    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
