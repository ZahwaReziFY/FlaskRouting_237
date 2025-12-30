from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index2.html")

@app.route("/tampilnama")
def tampil():
    nama = request.args.get("name_mhs")
    return render_template("index3.html", name2=nama)

if __name__ == "__main__":
    app.run(debug=True)