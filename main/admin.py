from django.contrib import admin
from .models import Students, Group, Teacher


@admin.register(Group)
class AdminGroup(admin.ModelAdmin):
    pass


@admin.register(Teacher)
class AdminTeacher(admin.ModelAdmin):
    pass

@admin.register(Students)
class AdminStudents(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'last_name',
        'age',
        'ball',
        'start_study',
    )
    search_fields = (
    'id',
    'name'    
    )
    list_filter = (
        'group',
    )
    ordering = (
        'age',
    )
    list_editable = ('ball',)
    list_per_page = 3
    # readonly_fields = ('group',)
    # fieldsets = (
    #     ('Основная информация :', {
    #         'fields': ('name', 'info','age','last_name')
    #     }),
    #     ('Группа',{
    #          'fields': ('group','ball')
    #     }),
    # )
    # prepopulated_fields = {'last_name': ('name',)}
    exclude = ('ball',)
    list_display_links = (
        'id',
        'name',
        'last_name'
    )
