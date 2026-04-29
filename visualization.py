import matplotlib.pyplot as plt
import seaborn as sns

def plot_product_frequency(df):
    df['ProductID'].value_counts().plot(kind='bar')
    plt.title("Product Purchase Frequency")
    plt.xlabel("Product ID")
    plt.ylabel("Count")
    plt.show()


def plot_top_rules(rules):
    if rules.empty:
        print("No rules to display")
        return

    top_rules = rules.sort_values(by='confidence', ascending=False).head(5)

    plt.bar(range(len(top_rules)), top_rules['confidence'])
    plt.xticks(range(len(top_rules)),
               [str(x) for x in top_rules['antecedents']], rotation=45)
    plt.title("Top Association Rules")
    plt.ylabel("Confidence")
    plt.show()


def plot_heatmap(basket):
    sns.heatmap(basket.corr())
    plt.title("Product Association Heatmap")
    plt.show()