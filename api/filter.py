import django_filters
from api.models import Product

class ProductFilter(django_filters.FilterSet):
    #name = django_filters.CharFilter(lookup_expr='exact','contains')
    #price = django_filters.CharFilter(lookup_expr='exact','lt','gt','range')

    class Meta:
        model = Product
        fields = {
            'name': ['exact','contains'],
            'price': ['exact','lt','gt','range']
        }
