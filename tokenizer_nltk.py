import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
nltk.download('punkt_tab')

# Φόρτωση των stop words
nltk.download('stopwords')
nltk.download('punkt')
stop_words = set(stopwords.words('greek'))  # Για τα Ελληνικά

# Κείμενο προς επεξεργασία
text = "Αυτό είναι ένα παράδειγμα κειμένου για την αφαίρεση των stop words."

# Tokenization
words = word_tokenize(text)

# Αφαίρεση stop words
filtered_words = [word for word in words if word.lower() not in stop_words]

print("Αφαιρεμένες λέξεις:", filtered_words)