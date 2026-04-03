import pymorphy3
import nltk
nltk.download('punkt_tab')
nltk.download('stopwords')

from nltk.corpus import stopwords

morph = pymorphy3.MorphAnalyzer()

word = "bi анализ - это очень круто, а ещё bi-аналитики классные ребята хых! bjbj гойда"
tokens = nltk.word_tokenize(word, language='russian')
print(tokens)


for i in tokens:
    parsed = morph.parse(i)[0]

    print(parsed.normal_form)
    print(parsed.tag.POS)          # часть речи (INFN — инфинитив? на самом деле VERB)
    print(parsed.tag.gender)       # род (masc)
    print(parsed.tag.number)       # число (sing)
    print(parsed.tag.case)