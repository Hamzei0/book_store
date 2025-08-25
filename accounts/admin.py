from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser
class CustomUserAdmin(UserAdmin):
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm
    model = CustomUser
    
    list_display = UserAdmin.list_display + ('age',)
    
    fieldsets = UserAdmin.fieldsets + (
        (None,{'fields':('age',)}),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None,{'fields':('age',)}),
    )

    
admin.site.register(CustomUser,CustomUserAdmin)
