# -*- coding: utf-8 -*-
import pdfplumber
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ----------------------------
# 1️⃣ NLP: Φόρτωση stopwords
# ----------------------------
nltk.download('stopwords')
nltk.download('punkt')
stop_words = set(stopwords.words('greek'))

# ----------------------------
# 2️⃣ Δημιουργία PDF με ελληνικά
# ----------------------------
pdf_file = "loan_contract_fixed.pdf"

# Καταχώρηση font που υποστηρίζει ελληνικά
# Προσοχή: δώσε σωστό path για το Arial.ttf ή άλλο font που υποστηρίζει ελληνικά
pdfmetrics.registerFont(TTFont('Arial', r'C:/Windows/Fonts/arial.ttf'))

# Δημιουργία canvas
c = canvas.Canvas(pdf_file, pagesize=A4)
c.setFont('Arial', 12)

# Κείμενο δανείου
text = """
Σύμβαση Δανείου

Ο Δανειολήπτης συμφωνεί να λάβει δάνειο από την Τράπεζα με το ποσό των 10.000 ευρώ.
Η διάρκεια αποπληρωμής είναι 24 μήνες με επιτόκιο 5% ετησίως.
Η Τράπεζα διατηρεί το δικαίωμα αναπροσαρμογής των όρων σε περίπτωση καθυστέρησης.
Ο Δανειολήπτης υποχρεούται να καταβάλλει μηνιαίες δόσεις στην προκαθορισμένη ημερομηνία.
"""

# Γράψιμο του κειμένου στο PDF
text_object = c.beginText(50, 800)
for line in text.splitlines():
    text_object.textLine(line)
c.drawText(text_object)
c.save()

print(f"Δημιουργήθηκε το PDF δανείου: {pdf_file}")

# ----------------------------
# 3️⃣ Εξαγωγή κειμένου από PDF
# ----------------------------
with pdfplumber.open(pdf_file) as pdf:
    text_from_pdf = ""
    for page in pdf.pages:
        page_text = page.extract_text()
        text_from_pdf += page_text

print("\nΚείμενο από PDF:")
print(text_from_pdf)

# ----------------------------
# 4️⃣ Tokenization & αφαίρεση stopwords
# ----------------------------
words = word_tokenize(text_from_pdf)
filtered_words = [word for word in words if word.lower() not in stop_words]

print("\nFiltered words (χωρίς stopwords):")
print(filtered_words)
