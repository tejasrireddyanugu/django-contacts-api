
from contacts.models import Contact


class ContactService:

    @staticmethod
    def create_contact(user, data):
        return Contact.objects.create(**data)

    @staticmethod
    def get_contacts(user):
        return Contact.objects.all()

    @staticmethod
    def update_contact(contact, data):
        for key, value in data.items():
            setattr(contact, key, value)
        contact.save()
        return contact

    @staticmethod
    def delete_contact(contact):
        contact.delete()
