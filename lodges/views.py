from django.shortcuts import render, get_object_or_404, redirect
from .models import Branch, Room
from .forms import BookingForm


def home(request):
    # company profile content passed to template
    branches = Branch.objects.all()
    return render(request, 'lodges/home.html', {'branches': branches})


def branches_list(request):
    branches = Branch.objects.all()
    return render(request, 'lodges/branches.html', {'branches': branches})


def branch_detail(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    rooms = branch.rooms.all()
    return render(request, 'lodges/branch_detail.html', {'branch': branch, 'rooms': rooms})


def booking_create(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            return render(request, 'lodges/booking_success.html', {'booking': booking})
    else:
        form = BookingForm()
    return render(request, 'lodges/booking_form.html', {'form': form})
