from django.contrib import admin
from .resource import PhoneResource
from import_export.admin import ImportExportModelAdmin
from .models import Phone

@admin.register(Phone)
class Phoneadmin(ImportExportModelAdmin):
    resource_class=PhoneResource
