from flask import Flask, render_template

app = Flask(__name__)

nav = [
    {"title": "Главная", "URL": "/"},
    {"title": "Исаги Ёити", "URL": "/isagi"},
    {"title": "Наги Сэйсиро", "URL": "/nagi"},
    {"title": "Бачира Мэгуру", "URL": "/bachira"},
    {"title": "Глоссарий", "URL": "/glossary"},
    {"title": "Об авторе", "URL": "/author"}
    
]


@app.context_processor
def navigation():
    return {"nav": nav}

@app.route("/")
def index():
    return render_template("index.html", name="Главная")

@app.route("/isagi")
def isagi():
    return render_template("isagi.html", name="Исаги Ёити")

@app.route("/nagi")
def nagi():
    return render_template("nagi.html", name="Наги Сэйсиро")

@app.route("/bachira")
def bachira():
    return render_template("bachira.html", name="Бачира Мэгуру")

@app.route("/glossary")
def glossary():
    return render_template("glossary.html", name="Глоссарий")

@app.route("/author")
def author():
    return render_template("author.html", name="Об авторе")