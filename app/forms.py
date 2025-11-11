from django import forms
from app.models import *
def check_for_len(value):
    if len(value)<=4:
        raise forms.ValidationError('length is verysmall')
def check_for_z(value):
    if value[0].lower()=='z':
        raise forms.ValidationError('invalid')
class CountryForm(forms.Form):
    cid=forms.IntegerField(label="Country ID")
    cname=forms.CharField(validators=[check_for_len],label="Country Name",max_length=100)
class CapitalForm(forms.Form):
    cid=forms.ModelChoiceField(label="Country",queryset=Country.objects.all())
    cpname=forms.CharField(validators=[check_for_z,check_for_len],label="Capital Name",max_length=100)
    cpid=forms.IntegerField(label="Capital ID")   