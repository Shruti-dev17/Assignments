from .models import blog_model
import django_filters
from django import forms

class filter_post(django_filters.FilterSet):
    date=django_filters.DateTimeFilter(field_name='creation_date',label="Date",widget=forms.DateInput(attrs={'type':'date'}),lookup_expr='date')

    class Meta:
        Model=blog_model
        fields=['date']