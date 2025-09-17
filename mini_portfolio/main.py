from flask import Flask, render_template

App = Flask(__name__)

@App.route('/')
def home():
    return render_template("home.html")


@App.route('/index')
def login():
    return render_template("index.html")

@App.route('/account')
def fillup():
    return render_template("account.html")

@App.route('/index1')
def about():
    return render_template("index1.html")



if __name__ == '__main__':
    App.run(debug=True)