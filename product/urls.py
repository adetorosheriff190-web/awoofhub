from django.urls import path
from product.views import DashBoard
urlpatterns = [
    path("all/", DashBoard.as_view())


]