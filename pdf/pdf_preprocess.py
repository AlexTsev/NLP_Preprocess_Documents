import pdfplumber
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

# Φόρτωση των stop words
nltk.download('stopwords')
nltk.download('punkt')
stop_words = set(stopwords.words('greek'))

# Εξαγωγή κειμένου από PDF
with pdfplumber.open("loan_contract.pdf") as pdf:
    text = ""
    for page in pdf.pages:
        text += page.extract_text()

# Tokenization
words = word_tokenize(text)

# Αφαίρεση stop words
filtered_words = [word for word in words if word.lower() not in stop_words]

print("Αφαιρεμένες λέξεις:", filtered_words)


#Ελέγξε το encoding του κειμένου από το PDF:

with pdfplumber.open("loan_contract.pdf") as pdf:
    text = ""
    for page in pdf.pages:
        page_text = page.extract_text()
        print(page_text)  # Έλεγξε πώς εμφανίζεται
        text += page_text


#Βεβαιώσου ότι το PDF έχει σωστά ελληνικά (UTF-8). Αν χρησιμοποιείς το ReportLab όπως στο προηγούμενο παράδειγμα, μπορείς να ορίσεις font που υποστηρίζει ελληνικά:

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

c = canvas.Canvas("loan_contract.pdf", pagesize=A4)

pdfmetrics.registerFont(TTFont('Arial', 'arial.ttf'))  # Υποστηρίζει ελληνικά
c.setFont('Arial', 12)

#Αν μετά το tokenization οι χαρακτήρες εξακολουθούν να εμφανίζονται λάθος, μπορείς να δοκιμάσεις να καθαρίσεις τα "λάθος" σύμβολα με encode/decode:

text = text.encode('utf-8', errors='ignore').decode('utf-8')