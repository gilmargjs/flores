from django.contrib import admin

from flower.models import Flowers, Category

class FlowersAdmin(admin.ModelAdmin):
    list_display = ('product', 'composition', 'category', 'value', 'image',)
    search_fields = ('product',)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

admin.site.register(Flowers, FlowersAdmin)
admin.site.register(Category, CategoryAdmin)