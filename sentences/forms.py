# forms.py
from django import forms
from .models import Sentence

class SentenceForm(forms.ModelForm):
    class Meta:
        model = Sentence
        fields = "__all__"
        widgets = {
            'english': forms.TextInput(attrs={'size': '50'}),
            'hebrew': forms.TextInput(attrs={'size': '50'}),
            'phonetic': forms.TextInput(attrs={'size': '50'}),
            "audio": forms.HiddenInput(),  # hide the Choose File field
        }
