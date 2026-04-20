from reportlab.pdfgen import canvas
from django.http import HttpResponse

def generate_contact_pdf(contact):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="contact.pdf"'

    p = canvas.Canvas(response)

    p.drawString(100, 800, f"Name: {contact.name}")
    p.drawString(100, 780, f"Email: {contact.email}")
    p.drawString(100, 760, f"Mobile: {contact.mobile}")
    p.drawString(100, 740, f"Subject: {contact.subject}")
    p.drawString(100, 720, f"Message: {contact.message}")
    p.drawString(100, 700, f"Created: {contact.created_at}")

    p.showPage()
    p.save()

    return response
