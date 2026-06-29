from django.urls import path
from user.views import HomeView, UserSerializers, SingleUserView

urlpatterns = [
    path("Home/", HomeView.as_view()),
    path('', UserSerializers.as_view()),
    path("<str:User_id>", SingleUserView.as_view())
]