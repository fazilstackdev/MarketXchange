from django.contrib import admin

# Register your models here.
from .models import Conversation,ConversationMessage

admin.site.register(Conversation)




@admin.register(ConversationMessage)
class ConversationMessageAdmin(admin.ModelAdmin):
    list_display = ['conversation']