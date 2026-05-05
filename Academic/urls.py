from django.urls import path

from Academic.views import SubjectViewSet

urlpatterns = [

    path("api/Subject/", SubjectViewSet.as_view({"get":"list", "post":"create"})),
    path("api/Subject/<int:pk>/", SubjectViewSet.as_view({"get":"retrieve", "delete":"destroy", "patch":"partial_update"})),


]