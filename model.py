# =========================
# model.py
# =========================
from mlxtend.frequent_patterns import apriori, association_rules

def train_model(basket):
    # Generate frequent itemsets
    frequent_items = apriori(basket, min_support=0.2, use_colnames=True)

    # Generate association rules
    rules = association_rules(frequent_items, metric="confidence", min_threshold=0.5)

    print("\nFrequent Itemsets:\n", frequent_items)
    print("\nAssociation Rules:\n", rules)

    return frequent_items, rules