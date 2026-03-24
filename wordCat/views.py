from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Word, Child

# Create your views here.
def home(req):
    ctx = {
        'children': Child.objects.all,
        'words': Word.objects.all
    }
    return render(req, 'home.html', ctx)

def add_word(req):
    if req.method == "POST":
        phrase = req.POST.get("word", "")
        child = req.POST.get("name", "")
        child=Child.objects.get(childName=child)

        for word in phrase.split(' '):
            if not Word.objects.filter(word=word.lower(), child=child).exists():
                Word.objects.create(word=word.lower(), child=child)
    return redirect("home")