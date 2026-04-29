# =========================
# main.py
# =========================
import pandas as pd
from preprocessing import preprocess_data, create_basket
from model import train_model
from visualization import plot_product_frequency, plot_top_rules, plot_heatmap

# Load dataset (FIXED PATH)
df = pd.read_csv(r"C:\Project\env\DA MINI PRO\retail_data.csv")

# Preprocess
df = preprocess_data(df)

# Create basket
basket = create_basket(df)

# Train model
frequent_items, rules = train_model(basket)

# Visualizations
plot_product_frequency(df)
plot_top_rules(rules)
plot_heatmap(basket)