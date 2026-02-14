from django.shortcuts import render, redirect
from .forms import AssignmentForm
from .models import Assignment

def submit_assignment(request):
    username = request.COOKIES.get('username')

    if request.method == 'POST':
        form = AssignmentForm(request.POST, request.FILES)
        if form.is_valid():
            response = redirect('assignment_list')
            response.set_cookie('username', form.cleaned_data['username'])
            form.save()
            return response
    else:
        form = AssignmentForm(initial={'username': username})

    return render(request, 'assignments/submit.html', {'form': form})

def assignment_list(request):
    assignments = Assignment.objects.all().order_by('-submitted_at')
    return render(request, 'assignments/list.html', {'assignments': assignments})
