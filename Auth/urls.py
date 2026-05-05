from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from Auth.views import UserViewSet

urlpatterns = [
    path("api/token/", TokenObtainPairView.as_view()),
    path("api/token/refresh/", TokenRefreshView.as_view()),
    path("api/User/", UserViewSet.as_view({"get":"list", "post":"create"})),
    path("api/User/<int:pk>", UserViewSet.as_view({"get":"retrieve", "patch":"partial_update","delete":"destroy"}))

]