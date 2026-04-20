from contacts.views import test_api, create_contact

urlpatterns = [
    path('test-api/', test_api),
    path('create-contact/', create_contact),
]
