from django.urls import path

from blog.models import Comment
from blog.views import BlogsViewSet, CommentsViewSet

urlpatterns = [
    path('blog/', BlogsViewSet.as_view({'post': 'create', 'get': 'list'})),
    path('comment/', CommentsViewSet.as_view({'post': 'create', 'get': 'list'})),
    path('blog/<int:pk>/', BlogsViewSet.as_view(
        {
            'get': 'retrieve',
            'delete': 'destroy',
            'put': 'update',
            'patch': 'partial_update'

        }
    )),
    path('comment/<int:pk>/', CommentsViewSet.as_view(
        {
            'get': 'retrieve',
            'delete': 'destroy',
            'put': 'update',
            'patch': 'partial_update'
        }
    ))
]
