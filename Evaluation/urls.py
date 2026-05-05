from django.urls import path

from Evaluation.views import EvaluationViewSet

urlpatterns = [
    path("api/Evaluation/", EvaluationViewSet.as_view({"get":"list", "post":"create"})),
    path("api/Evaluation/<int:pk>/", EvaluationViewSet.as_view({"get":"retrieve", "patch":"partial_update", "delete":"destroy"}))
]