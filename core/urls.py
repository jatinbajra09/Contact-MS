from django.urls import path
from .views import Home, Add_Contact, Delete_Contact, Edit_Contact

urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('add-contact/', Add_Contact.as_view(), name='add-contact'),
    path('delete-contact/', Delete_Contact.as_view(), name='delete-contact'),
    path('edit-contact/<int:id>/', Edit_Contact.as_view(), name='edit-contact')
]
