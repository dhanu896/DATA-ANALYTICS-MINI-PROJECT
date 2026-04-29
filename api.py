from flask import Flask, jsonify
import pandas as pd
from preprocessing import preprocess_data, create_basket
from model import train_model
from collections import Counter

app = Flask(__name__)

# Your existing code
df = pd.read_csv(r"C:\Project\env\DA MINI PRO\retail_data.csv")
df = preprocess_data(df)
basket = create_basket(df)
frequent_items, rules = train_model(basket)

@app.route('/api/analysis')
def get_analysis():
    # Product Frequency
    product_freq = df['ProductID'].value_counts().head(15).reset_index()
    product_freq.columns = ['product_id', 'count']
    
    # Top Rules
    top_rules = rules.sort_values('confidence', ascending=False).head(10).to_dict('records')
    for rule in top_rules:
        rule['antecedents'] = list(rule['antecedents'])
    
    return jsonify({
        'product_frequency': product_freq.to_dict('records'),
        'top_rules': top_rules,
        'total_items': df['ProductID'].nunique(),
        'total_transactions': len(df),
        'top_support': rules['support'].max(),
        'top_confidence': rules['confidence'].max(),
        'heatmap_data': []  # Add correlation matrix if needed
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)