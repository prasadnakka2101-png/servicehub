from django.contrib import admin
from .models import User,Category,ProviderService,Booking,Review

# Register your models here.

class ProviderServiceAdmin(admin.ModelAdmin):
    list_display=('provider','category','price','is_approved')
    list_filter = ('is_approved', 'category')
    list_editable = ('is_approved',)

admin.site.register(User)
admin.site.register(Category)
admin.site.register(ProviderService,ProviderServiceAdmin)
admin.site.register(Booking)
admin.site.register(Review)
