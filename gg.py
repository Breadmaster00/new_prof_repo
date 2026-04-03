import pandas as pd

# не работает, требует какую-то библиотеку lxml :(
file = open("module_a_html/competencies/registry.html")
df = pd.read_html(file)
print(df[0])