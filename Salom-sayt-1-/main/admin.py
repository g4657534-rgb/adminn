from django.contrib import admin
from .models import Student



@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age')
    list_display_links = ('name', )
    list_filter = ('age',)
    search_fields = ('name',)



