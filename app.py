from flask import Flask,request,jsonify,render_template
from flask_cors import CORS

app = Flask("__name__")
CORS(app)

@app.route("/")
def home():
    return "Welcome to home page"
    

@app.route("/index")
def index():
    return render_template("index.html" , name ="Javid Ali")

@app.route("/form")
def frm():
    return render_template("form.html")




if __name__ == "__main__":
    app.run(debug = True)