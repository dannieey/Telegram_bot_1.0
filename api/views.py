from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from .serializers import UserSerializer, ItemSerializer, OrderSerializer
from .models import Item, Order

#LOGIN
@api_view(["POST"])
def login_view(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if not username or not password:
        return Response({"detail": "Username и password обязательны"}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.filter(username=username).first()
    if user and user.check_password(password):
        serializer = UserSerializer(user)
        return Response(serializer.data)
    return Response({"detail": "Неверный логин или пароль"}, status=status.HTTP_400_BAD_REQUEST)


# GET USERS
@api_view(["GET"])
def get_users(request):
    user_id = request.GET.get("id")
    if user_id:
        user = User.objects.filter(id=user_id).first()
        if not user:
            return Response({"detail": "Пользователь не найден"}, status=status.HTTP_404_NOT_FOUND)
        serializer = UserSerializer(user)
        return Response(serializer.data)

    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)


#CREATE USER
@api_view(["POST"])
def create_user(request):
    data = request.data
    username = data.get("username")
    password = data.get("password")
    role = data.get("role", "user")  # По умолчанию роль user

    if not username or not password:
        return Response({"detail": "Username и password обязательны"}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({"detail": "Пользователь с таким username уже существует"}, status=status.HTTP_400_BAD_REQUEST)

    user = User(username=username, role=role)
    user.set_password(password)
    user.save()

    serializer = UserSerializer(user)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


# UPDATE USER
@api_view(["PUT"])
def update_user(request, id):
    user = User.objects.filter(id=id).first()
    if not user:
        return Response({"detail": "Пользователь не найден"}, status=status.HTTP_404_NOT_FOUND)

    data = request.data
    user.username = data.get("username", user.username)
    user.first_name = data.get("first_name", user.first_name)
    user.last_name = data.get("last_name", user.last_name)
    role = data.get("role")
    if role:
        user.role = role

    new_password = data.get("password")
    if new_password:
        user.set_password(new_password)

    user.save()
    serializer = UserSerializer(user)
    return Response(serializer.data)


#DELETE USER
@api_view(["DELETE"])
def delete_user(request, id):
    user = User.objects.filter(id=id).first()
    if not user:
        return Response({"detail": "Пользователь не найден"}, status=status.HTTP_404_NOT_FOUND)

    user.delete()
    return Response({"status": "deleted"})


#ITEMS
@api_view(["GET"])
def get_items(request):
    items = Item.objects.all()
    serializer = ItemSerializer(items, many=True)
    return Response(serializer.data)

@api_view(["GET"])
def get_item(request, id):
    item = Item.objects.filter(id=id).first()
    if not item:
        return Response({"detail": "Товар не найден"}, status=status.HTTP_404_NOT_FOUND)
    serializer = ItemSerializer(item)
    return Response(serializer.data)

@api_view(["POST"])
def create_item(request):
    serializer = ItemSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["PUT"])
def update_item(request, id):
    item = Item.objects.filter(id=id).first()
    if not item:
        return Response({"detail": "Товар не найден"}, status=status.HTTP_404_NOT_FOUND)
    serializer = ItemSerializer(item, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["DELETE"])
def delete_item(request, id):
    item = Item.objects.filter(id=id).first()
    if not item:
        return Response({"detail": "Товар не найден"}, status=status.HTTP_404_NOT_FOUND)
    item.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(["POST"])
def create_order_view(request):
    data = request.data
    # допустим, у тебя есть модель Order
    order = Order.objects.create(
        user_id=data["user_id"],
        item_id=data["item_id"],
        quantity=data["quantity"]
    )
    serializer = OrderSerializer(order)
    return Response(serializer.data, status=status.HTTP_201_CREATED)

@api_view(["GET"])
def get_orders(request):
    orders = Order.objects.all()
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)

# Создание нового заказа
@api_view(["POST"])
def create_order(request):
    data = request.data
    order = Order.objects.create(
        user_id=data["user_id"],
        item_id=data["item_id"],
        quantity=data["quantity"]
    )
    serializer = OrderSerializer(order)
    return Response(serializer.data, status=status.HTTP_201_CREATED)