from django.urls import path

from Attribute.views import AttributeViewSet, ReachViewSet

urlpatterns = [

    path("api/Attribute/", AttributeViewSet.as_view({"get":"list","post":"create"})),
    path("api/Attribute/<int:pk>/", AttributeViewSet.as_view({"get": "retrieve", "delete": "destroy","patch":"partial_update"})),

    path("api/Reach/", ReachViewSet.as_view({"get":"list","post":"create"})),
    path("api/Reach/<int:pk>/", ReachViewSet.as_view({"get": "retrieve", "delete": "destroy","patch":"partial_update"})),

]