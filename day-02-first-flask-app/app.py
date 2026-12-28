from flask import Flask

app=Flask(__name__)
@app.route("/")
def home():
    return "30 days of backend with python and flask"

@app.route("/about")
def about():
    return "I am learning flask and python for backend development"

@app.route("/contact")
def contact():
    return "You can reach me at kittycat@gmail.com"


if __name__=="__main__":
    app.run(debug=True)