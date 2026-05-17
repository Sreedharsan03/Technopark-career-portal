from django.contrib import admin
from . models import Job_details
# Register your models here.

class Job_detailsAdmin(admin.ModelAdmin):
    list_display = ["job_requirement","company_name","job_closing_date","job_posted_date","job_email"]
admin.site.register(Job_details, Job_detailsAdmin)
