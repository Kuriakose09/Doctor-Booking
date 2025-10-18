from django.shortcuts import redirect, render
from django.http import HttpResponse
from .models import departments,doctor,booking
from .forms import bookingform
# Create your views here.


def index(request):
    # dec_pro={
    #     'pro' : Profile.objects.all()
    # }
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")

def booking(request):
    form=bookingform()
    dec_book={
        'form' : form
    }
    if request.method == 'POST':
        form = bookingform(request.POST, request.FILES)  # <-- IMPORTANT
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request,"booking.html", dec_book)

def doctors(request):
    dec_doc={
        'doct' : doctor.objects.all()
    }
    return render(request,"doctors.html",dec_doc)

def contact(request):
    return render(request,"contact.html")

def department(request):
    dec_dept={
        'dept' : departments.objects.all()
    }
    return render(request,"department.html",dec_dept)

# def addimage(request):
#     if request.method == 'POST':
#         form = ProfileForm(request.POST, request.FILES)  # <-- IMPORTANT
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     # else:
#     #     form = ProfileForm()
#     # return render(request, 'upload.html', {'form': form})
#     return render(request,'addimage.html')