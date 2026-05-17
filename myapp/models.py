from django.db import models

# Create your models here.
class Job_details(models.Model):
    job_requirement=models.CharField(max_length=100)
    company_name=models.CharField(max_length=100)
    job_closing_date=models.DateTimeField()
    job_posted_date=models.DateTimeField()
    job_email=models.EmailField(null=True)
    images = models.ImageField(upload_to='images/', null=True, blank=True)

    class Meta:
        verbose_name_plural="Job"
    def __str__(self):
        return self.company_name