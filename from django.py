from django.contrib import admin
from .models import Locomotive

@admin.register(Locomotive)
class LocomotiveAdmin(admin.ModelAdmin):
    list_display = ('loco_id', 'depo', 'loco_type', 'year')
    search_fields = ('loco_id', 'depo')