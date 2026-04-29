from flask import Flask, request, render_template
import pandas as pd
import pickle

app = Flask(__name__)

# Load rules (you can save rules using pickle)
rules = pickle.load(open("rules.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    product = request.form['product']

    # Find recommendations
    recommendations = rules[rules['antecedents']
                            .apply(lambda x: product in list(x))]

    result = [list(r) for r in recommendations['consequents'].head(3)]

    return render_template("index.html", result=result)

if __name__ == '__main__':
    app.run(debug=True)