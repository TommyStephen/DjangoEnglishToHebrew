from django.shortcuts import render, get_object_or_404
from .models import Category, Sentence
import os
from django.http import JsonResponse
from django.conf import settings
from django.utils.text import slugify
from gtts import gTTS

def generate_audio(request):
    """
    Generate audio from Hebrew text.
    Filename = phonetic.mp3 (fallback: english)
    """
    try:
        hebrew_text = request.GET.get("hebrew", "").strip()
        phonetic = request.GET.get("phonetic", "").strip()
        english = request.GET.get("english", "").strip()

        if not hebrew_text:
            return JsonResponse({"error": "Hebrew text is required"}, status=400)

        # Determine filename (phonetic preferred)
        base_text = phonetic
        filename = f"{slugify(base_text)}.mp3"
        audio_dir = os.path.join(settings.MEDIA_ROOT, "audio")
        os.makedirs(audio_dir, exist_ok=True)
        filepath = os.path.join(audio_dir, filename)

        # Generate MP3 only if it doesn't exist
        if not os.path.exists(filepath):
            tts = gTTS(text=hebrew_text, lang="iw", slow=False)
            tts.save(filepath)

        return JsonResponse({"filename": f"audio/{filename}"})

    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({"error": str(e)}, status=500)

def home(request):
    categories = Category.objects.all()
    # get the first category as default
    first_category = categories.first()
    sentences = Sentence.objects.filter(category=first_category) if first_category else []
    context = {
        'categories': categories,
        'sentences': sentences,
        'selected_category': first_category
    }
    return render(request, 'sentences/home.html', context)


def sentences_by_category(request, category_id):
    categories = Category.objects.all()
    selected_category = get_object_or_404(Category, pk=category_id)
    sentences = Sentence.objects.filter(category=selected_category)
    context = {
        'categories': categories,
        'sentences': sentences,
        'selected_category': selected_category
    }
    return render(request, 'sentences/home.html', context)