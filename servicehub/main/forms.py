import datetime
from django import forms
from .models import Category, User

class SignupForm(forms.Form):
    username = forms.CharField(max_length=150)
    email = forms.EmailField(required=False)
    password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=User.ROLE_CHOICES)
    phone = forms.CharField(max_length=15, required=False)
    area = forms.CharField(max_length=100, required=False)

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Username already exists')
        return username

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

class ProfileForm(forms.Form):
    email = forms.EmailField(required=False)
    phone = forms.CharField(max_length=15, required=False)
    area = forms.CharField(max_length=100, required=False)

class ServiceForm(forms.Form):
    category = forms.ModelChoiceField(queryset=Category.objects.all())
    price = forms.DecimalField(max_digits=8, decimal_places=2)
    experience_years = forms.IntegerField(min_value=0)
    description = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)

class EditServiceForm(forms.Form):
    price = forms.DecimalField(max_digits=8, decimal_places=2)
    experience_years = forms.IntegerField(min_value=0)
    description = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)

SLOT_CHOICES = [
    ('09:00-10:00', '09:00-10:00'),
    ('10:00-11:00', '10:00-11:00'),
    ('11:00-12:00', '11:00-12:00'),
    ('14:00-15:00', '14:00-15:00'),
    ('15:00-16:00', '15:00-16:00'),
    ('16:00-17:00', '16:00-17:00'),
]

class BookingForm(forms.Form):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    time_slot = forms.ChoiceField(choices=SLOT_CHOICES)
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}))

    def clean_date(self):
        date = self.cleaned_data['date']
        if date < datetime.date.today():
            raise forms.ValidationError('Please choose a future date.')
        return date

class ReviewForm(forms.Form):
    rating = forms.IntegerField(min_value=1, max_value=5)
    comment = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)