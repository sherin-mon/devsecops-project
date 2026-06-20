from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hei Mari Muthu enna panre niiiiiiiiiiiiiiii ........................."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
