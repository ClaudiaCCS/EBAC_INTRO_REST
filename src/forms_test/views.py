from django.shortcuts import render
from django.forms import formset_factory, modelformset_factory

from .forms import TestForm, ProductModelForm
from .models import Product


# Create your views here.

def home(request):
    ProductModelFormSet = modelformset_factory(Product, form = ProductModelForm)
    formset = ProductModelFormSet(request.POST or None, queryset=Product.objects.all())

    print("formset.data")
    print(formset.data)

    print("formset.errors")
    print(formset.errors)

    formset.clean()
    if formset.is_valid():
        print("ModelFormset es valido")
        formset.save()

    context = {
        "formset":formset
    }

    return render(request, "formset_view.html", context)



# def home(request):
#     TestFormSet = formset_factory(TestForm, extra=3)
#     formset = TestFormSet(request.POST or None)
#     for form in formset:
#         print(form.data)
#     context = {
#         "formset": formset
#     }
#     return render(request, "formset_view.html", context)




# def home_product(request):
#     #if request.method == "POST":
#     form = ProductModelForm(request.POST)

#     if form.is_valid():
#         form.save()
#     return render(request, "forms.html", {"form":form})


# def home(request):
#     initial_data = {
#         "un_texto":"Texto inicial",
#         "booleano": True,
#         #"entero": 100,
#         #"correo": "test@correo.com"
#     }
#     form = TestForm(request.POST or None, initial=initial_data)
#     if form.is_valid():
#         print(form.cleaned_data)
#     return render(request, "forms.html", {"form":form})