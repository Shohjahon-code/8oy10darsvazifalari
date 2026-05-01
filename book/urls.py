from rest_framework.routers import SimpleRouter, DefaultRouter
from .views import BookViewSet, CommentViewSet, AuthorViewSet


router = SimpleRouter()
router.register('book', BookViewSet)
router.register('comment', CommentViewSet)
router.register('author', AuthorViewSet)

urlpatterns = router.urls