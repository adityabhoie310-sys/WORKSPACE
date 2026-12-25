from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def welcome():
    return "<html><h2>Welcome to the Flask Course</h2></html>"


@app.route("/index", methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        return f'Hello {name}!'

    return render_template('form.html')


@app.route('/success/<int:score>')
def success(score):
    if score >= 50:
        res = "PASS"
    else:
        res = "FAIL"

    return render_template('result.html', results=res)


if __name__ == "__main__":
    app.run(debug=True)

