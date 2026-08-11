# import pandas as pd
# from mlxtend.preprocessing import TransactionEncoder
# from mlxtend.frequent_patterns import apriori, association_rules

# # Transactions
# transactions = [
#     ['Milk', 'Bread'],
#     ['Milk', 'Bread', 'Butter'],
#     ['Milk', 'Eggs'],
#     ['Bread', 'Butter'],
#     ['Milk', 'Bread', 'Butter']
# ]

# # Convert to one-hot encoding
# te = TransactionEncoder()
# te_array = te.fit(transactions).transform(transactions)

# df = pd.DataFrame(te_array, columns=te.columns_)

# # Frequent Itemsets
# frequent = apriori(df, min_support=0.4, use_colnames=True)

# print(frequent)

# # Association Rules
# rules = association_rules(
#     frequent,
#     metric="confidence",
#     min_threshold=0.6
# )

# print(rules[["antecedents",
#              "consequents",
#              "support",
#              "confidence",
#              "lift"]]) 



import pandas as pd
from sklearn.decomposition import PCA

# Dataset
data = {
    "Height": [150, 152, 155, 170, 172],
    "Weight": [45, 47, 50, 70, 72],
    "Age": [20, 21, 22, 23, 24]
}

df = pd.DataFrame(data)

print("Original Data")
print(df)

# Apply PCA
pca = PCA(n_components=2)

reduced_data = pca.fit_transform(df)

print("\nReduced Data")
print(reduced_data)