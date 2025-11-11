from django.shortcuts import render
from app.forms import *
from app.models import *
from django.http import HttpResponse
# Create your views here.
def insert_countryform(request):
    EQCDJFO=CountryForm()
    if request.method=="POST":
        CDO=CountryForm(request.POST)
        if CDO.is_valid():
            cid=CDO.cleaned_data['cid']
            cname=CDO.cleaned_data['cname']
            TCO=Country.objects.get_or_create(cid=cid,cname=cname)
            if TCO[1]:
                return HttpResponse('created')
        else:
            return HttpResponse("Invalid Data")
    return render(request,'insert_countryform.html',{'EQCDJFO':EQCDJFO})
def insert_capitalform(request):
    EQCPDJFO=CapitalForm()
    d={'EQCPDJFO':EQCPDJFO}
    if request.method=="POST":
        CPDO=CapitalForm(request.POST)
        if CPDO.is_valid():
            cid=CPDO.cleaned_data['cid']
            cpname=CPDO.cleaned_data['cpname'] 
            cpid=CPDO.cleaned_data['cpid']
            TCPO=Capital.objects.get_or_create(cid=cid,cpname=cpname,cpid=cpid)
            if TCPO[1]:
                return HttpResponse('created')
            else:
                return HttpResponse('invalid')

            
        else:
            return HttpResponse("Invalid Data")
    return render(request,'insert_capitalform.html',d)
