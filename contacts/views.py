from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Contact
from .serializers import ContactSerializer
from services.contact_service import ContactService


class ContactListView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ContactSerializer

    def get_queryset(self):
        return ContactService.get_contacts(self.request.user)

    def perform_create(self, serializer):
        ContactService.create_contact(
            self.request.user,
            serializer.validated_data
        )


class ContactDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ContactSerializer

    def get_queryset(self):
        return ContactService.get_contacts(self.request.user)

    def perform_update(self, serializer):
        ContactService.update_contact(
            self.get_object(),
            serializer.validated_data
        )

    def perform_destroy(self, instance):
        ContactService.delete_contact(instance)
