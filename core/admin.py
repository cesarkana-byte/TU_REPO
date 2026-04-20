from django.contrib import admin, messages
from .models import Cliente, Categoria, Producto

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombres', 'apellidos', 'dni', 'telefono', 'email')
    search_fields = ('nombres', 'apellidos', 'dni')


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'categoria')
    actions = ['incrementar_stock']

    def incrementar_stock(self, request, queryset):
        queryset.update(stock=models.F('stock') + 20)

        self.message_user(
            request,
            "Stock incrementado en 20 unidades"
        )
