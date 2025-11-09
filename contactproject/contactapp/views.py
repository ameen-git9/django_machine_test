from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import ContactForm, UserRegisterForm, UserLoginForm
from .models import Contact

class HomeView(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return redirect("login")
        contacts = Contact.objects.filter(user=request.user)
        return render(request, "home.html", {"contacts": contacts})

class ContactCreateView(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return redirect("login")
        form = ContactForm()
        return render(request, "edit_contact.html", {"form": form})

    def post(self, request):
        if not request.user.is_authenticated:
            return redirect("login")
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.user = request.user
            contact.save()
            messages.success(request, "Contact added")
            return redirect("home")
        return render(request, "edit_contact.html", {"form": form})

class ContactUpdateView(View):
    def get(self, request, id):
        if not request.user.is_authenticated:
            return redirect("login")
        try:
            contact = Contact.objects.get(id=id, user=request.user)
        except Contact.DoesNotExist:
            return redirect("home")
        form = ContactForm(instance=contact)
        return render(request, "edit_contact.html", {"form": form, "contact": contact})

    def post(self, request, id):
        if not request.user.is_authenticated:
            return redirect("login")
        try:
            contact = Contact.objects.get(id=id, user=request.user)
        except Contact.DoesNotExist:
            return redirect("home")
        form = ContactForm(request.POST, request.FILES, instance=contact)
        if form.is_valid():
            form.save()
            messages.success(request, "Contact updated")
            return redirect("home")
        return render(request, "edit_contact.html", {"form": form, "contact": contact})

class ContactDeleteView(View):
    def post(self, request, id):
        if not request.user.is_authenticated:
            return redirect("login")
        try:
            contact = Contact.objects.get(id=id, user=request.user)
            contact.delete()
            messages.success(request, "Contact deleted")
        except Contact.DoesNotExist:
            pass
        return redirect("home")

class RegisterView(View):
    def get(self, request):
        form = UserRegisterForm()
        return render(request, "register.html", {"form": form})

    def post(self, request):
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            messages.success(request, "Register success, login now")
            return redirect("login")
        return render(request, "register.html", {"form": form})

class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect("home")
        form = UserLoginForm()
        return render(request, "login.html", {"form": form})

    def post(self, request):
        form = UserLoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"]
            )
            if user:
                login(request, user)
                return redirect("home")
        return render(request, "login.html", {"form": form})

def logoutUser(request):
    logout(request)
    return redirect("login")
