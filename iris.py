from sklearn import datasets
import pandas as pd

data = datasets.load_iris()
print(data)

df = pd.DataFrame(data.data, columns=data.feature_names)

