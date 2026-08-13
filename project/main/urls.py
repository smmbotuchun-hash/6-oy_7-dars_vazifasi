from django.urls import path
from .views import *

urlpatterns = [

    path('', all_menu, name='menu'),
    path('category/<int:cat_id>/', category_filter, name='category'),
    path('detail/<int:pr_id>/', one_product, name='detail'),
    path('add_comment/<int:pr_id>/', add_comment, name='add_comment'),
]
