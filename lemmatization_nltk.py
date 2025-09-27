import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Κατεβάζουμε τα απαραίτητα πακέτα (την πρώτη φορά)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

text = "The cats are sitting on the mats and chasing mice."

# Tokenization
tokens = word_tokenize(text)

# Stop words
stop_words = set(stopwords.words('english'))

# Lemmatizer
lemmatizer = WordNetLemmatizer()

# Αφαίρεση stop words + lemmatization
filtered_lemmas = [lemmatizer.lemmatize(w.lower()) for w in tokens if w.lower() not in stop_words]

print(filtered_lemmas)
