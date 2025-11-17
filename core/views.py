from django.shortcuts import render, redirect
from django.views import View
from .models import Contact
from .forms import AddContactForm

# Create your views here.

class Home(View):
    def get(self, request):
        contact_data = Contact.objects.all()
        return render(request, 'core/home.html', {'contactdata':contact_data})
    
class Add_Contact(View):
    def get(self, request):
        fm = AddContactForm()
        return render(request, 'core/add-contact.html', {'form':fm})

    def post(self, request):
        fm = AddContactForm(request.POST)
        if fm.is_valid():
            fm.save()
            if 'submit_add_another' in request.POST:
                return redirect(request.path)
            else:
                return redirect('/')
        else:
            return render(request, 'core/add-contact.html', {'form':fm})
        
class Delete_Contact(View):
    def post(self, request):
        data = request.POST
        id = data.get('id')
        contactdata = Contact.objects.get(id=id)
        contactdata.delete()
        return redirect('/')
    
class Edit_Contact(View):
    def get(self, request, id):
        con = Contact.objects.get(id=id)
        fm = AddContactForm(instance=con)
        return render(request, 'core/edit-contact.html', {'form':fm})
    
    def post(self, request, id):
        con = Contact.objects.get(id=id)
        fm = AddContactForm(request.POST, instance=con)
        if fm.is_valid():
            fm.save()
            return redirect('/')