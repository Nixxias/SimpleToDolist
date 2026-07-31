from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add_list/', views.add_list, name='add_list'),
    path('rename_list/<int:list_id>/', views.rename_list, name='rename_list'),
    path('delete_list/<int:list_id>/', views.delete_list, name='delete_list'),
    path('add_item/<int:list_id>/', views.add_item, name='add_item'),
    path('toggle_item/<int:item_id>/', views.toggle_item, name='toggle_item'),
    path('edit_item/<int:item_id>/', views.edit_item, name='edit_item'),
    path('delete_item/<int:item_id>/', views.delete_item, name='delete_item'),
    path('reorder_items/', views.reorder_items, name='reorder_items'),
    path('item_updates/<int:item_id>/', views.get_item_updates, name='get_item_updates'),
    path('add_item_update/<int:item_id>/', views.add_item_update, name='add_item_update'),
    path('delete_item_update/<int:update_id>/', views.delete_item_update, name='delete_item_update'),
    path('move_item/<int:item_id>/', views.move_item, name='move_item'),
    path('save_note/<int:list_id>/', views.save_note, name='save_note'),
    path('reorder_lists/', views.reorder_lists, name='reorder_lists'),
]