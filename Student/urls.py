from django.urls import path

from Student.views import StudentViewSet

urlpatterns = [
    path("api/Student/", StudentViewSet.as_view({"get":"list", "post":"create"})),
    path("api/Student/<int:pk>/", StudentViewSet.as_view({"patch":"partial_update", "get": "retrieve", "delete":"destroy"}))
]