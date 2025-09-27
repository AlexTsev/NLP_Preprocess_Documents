import spacy

# Φόρτωση του προεκπαιδευμένου μοντέλου για τα Ελληνικά
nlp = spacy.load('el_core_news_sm')

# Κείμενο προς επεξεργασία
text = "Αυτό είναι ένα παράδειγμα κειμένου για την αφαίρεση των stop words."

# Δημιουργία αντικειμένου Doc
doc = nlp(text)

# Αφαίρεση stop words
filtered_words = [token.text for token in doc if not token.is_stop]

print("Αφαιρεμένες λέξεις:", filtered_words)