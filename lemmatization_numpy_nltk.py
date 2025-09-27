import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import numpy as np

# Download necessary NLTK data
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Sample text
text = "The quick brown fox jumps over the lazy dogs."

# Tokenize
tokens = word_tokenize(text)

# Convert tokens to a NumPy array
tokens_array = np.array(tokens)
print("Tokens as NumPy array:", tokens_array)

# Remove stopwords
stop_words = set(stopwords.words('english'))
filtered_tokens = np.array([token for token in tokens_array if token.lower() not in stop_words])
print("Filtered tokens:", filtered_tokens)

# Lemmatize
lemmatizer = WordNetLemmatizer()
lemmatized_tokens = np.array([lemmatizer.lemmatize(token) for token in filtered_tokens])
print("Lemmatized tokens:", lemmatized_tokens)
