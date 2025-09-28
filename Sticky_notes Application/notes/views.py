from django.shortcuts import render, redirect
from .models import StickyNote
from django.http import Http404

def home(request):
    return render(request, 'notes/home.html')

def note_list(request):
    notes = StickyNote.objects.all()
    return render(request, 'notes/note_list.html', {'notes': notes})

def note_create(request):
    if request.method == 'POST':
        title = request.POST.get('title', '')
        content = request.POST.get('content', '')
        if title:  # Only create if title is provided
            StickyNote.objects.create(title=title, content=content)
            return redirect('note_list')
        else:
            # Optionally, show an error message
            return render(request, 'notes/note_form.html', {'error': 'Title is required'})
    return render(request, 'notes/note_form.html')

def note_update(request, pk):
    try:
        note = StickyNote.objects.get(pk=pk)
    except StickyNote.DoesNotExist:
        raise Http404("Note does not exist")
    
    if request.method == 'POST':
        note.title = request.POST['title']
        note.content = request.POST['content']
        note.save()
        return redirect('note_list')
    return render(request, 'notes/note_form.html', {'note': note})

def note_delete(request, pk):
    try:
        note = StickyNote.objects.get(pk=pk)
    except StickyNote.DoesNotExist:
        raise Http404("Note does not exist")
    
    note.delete()
    return redirect('note_list')

