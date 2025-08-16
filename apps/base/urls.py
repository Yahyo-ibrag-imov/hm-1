from django.urls import path
from apps.base.views import PostlistAPIView

urlpatterns = [
    path("api/posts/",PostlistAPIView.as_view()),
]

