# admin.py
from django.contrib import admin
from django.utils.text import slugify
from gtts import gTTS
import os
from django.conf import settings
from django.core.files import File
from django.utils.html import format_html
from .models import Sentence, Category
from .forms import SentenceForm
from io import BytesIO
from django.core.files.base import ContentFile

@admin.register(Sentence)
class SentenceAdmin(admin.ModelAdmin):
    form = SentenceForm
    list_display = ("english", "hebrew", "phonetic", "audio_file", "row_actions")
    list_display_links = ("english",)
    list_filter = ("category",)
    search_fields = ("english", "hebrew", "phonetic")

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        
        if obj.hebrew:
            from gtts import gTTS
            from django.utils.text import slugify

            filename = f"{slugify(obj.phonetic or obj.english)}.mp3"
            tts = gTTS(text=obj.hebrew, lang="iw", slow=False)

            buffer = BytesIO()
            tts.write_to_fp(buffer)
            buffer.seek(0)

            obj.audio.save(filename, ContentFile(buffer.read()), save=False)
            obj.save()

        # if obj.hebrew and not obj.audio:
        #     # Build filename
        #     base_text = obj.phonetic or obj.english or "sentence"
        #     filename = f"{slugify(base_text)}.mp3"

        #     audio_dir = os.path.join(settings.MEDIA_ROOT, "audio")
        #     os.makedirs(audio_dir, exist_ok=True)
        #     filepath = os.path.join(audio_dir, filename)

        #     # Generate only if file does not exist
        #     if not os.path.exists(filepath):
        #         tts = gTTS(text=obj.hebrew, lang="iw", slow=False)
        #         tts.save(filepath)

        #     # Attach file
        #     with open(filepath, "rb") as f:
        #         obj.audio.save(filename, File(f), save=False)

       

    def audio_file(self, obj):
        if obj.audio:
            return format_html('<audio controls src="{}" style="width:200px"></audio>', obj.audio.url)
        return "-"
    audio_file.short_description = "Audio"

    def row_actions(self, obj):
        return format_html(
            '<a class="button" href="{}">Edit</a> '
            '<a class="button" href="{}">Delete</a>',
            f'/admin/sentences/sentence/{obj.id}/change/',
            f'/admin/sentences/sentence/{obj.id}/delete/'
        )
    row_actions.short_description = "Actions"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
