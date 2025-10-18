from django.contrib import admin
from .models import departments
from .models import doctor
# from .models import Profile
from .models import booking

# Register your models here.
admin.site.register(departments)
admin.site.register(doctor)
# admin.site.register(Profile)
admin.site.register(booking)