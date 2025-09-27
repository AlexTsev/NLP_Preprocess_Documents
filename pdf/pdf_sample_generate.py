from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Όνομα αρχείου PDF
filename = "loan_contract.pdf"

c = canvas.Canvas(filename, pagesize=A4)
width, height = A4

# Δειγματικό κείμενο δανείου
text = """
Σύμβαση Δανείου

Ο Δανειολήπτης συμφωνεί να λάβει δάνειο από την Τράπεζα με το ποσό των 10.000 ευρώ.
Η διάρκεια αποπληρωμής είναι 24 μήνες με επιτόκιο 5% ετησίως.
Η Τράπεζα διατηρεί το δικαίωμα αναπροσαρμογής των όρων σε περίπτωση καθυστέρησης.
Ο Δανειολήπτης υποχρεούται να καταβάλλει μηνιαίες δόσεις στην προκαθορισμένη ημερομηνία.
"""

# Γράφουμε το κείμενο στο PDF
text_object = c.beginText(50, height - 50)
for line in text.splitlines():
    text_object.textLine(line)
c.drawText(text_object)
c.save()

print("Δημιουργήθηκε το PDF δανείου:", filename)
