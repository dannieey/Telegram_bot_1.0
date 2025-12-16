from django.urls import path
from .views import (
    login_view,
    get_users, create_user, update_user, delete_user,
    get_items, create_item, update_item, delete_item, get_item,
    get_orders, create_order
)

urlpatterns = [
    # Аутентификация
    path("auth/login/", login_view, name="login"),

    # Пользователи
    path("users/", get_users, name="get_users"),
    path("users/create/", create_user, name="create_user"),
    path("users/<int:id>/update/", update_user, name="update_user"),
    path("users/<int:id>/delete/", delete_user, name="delete_user"),

    # Товары (Items)
    path("items/", get_items),
    path("items/<int:id>/", get_item),
    path("items/add/", create_item),
    path("items/update/<int:id>/", update_item),
    path("items/delete/<int:id>/", delete_item),


# ====== Заказы ======
    path("orders/", get_orders),
    path("orders/create/", create_order),
]
