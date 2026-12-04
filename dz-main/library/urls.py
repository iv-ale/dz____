from rest_framework.routers import DefaultRouter
from .views import AuthorsViewSet, BooksViewSet

router = DefaultRouter()
router.register("authors", AuthorsViewSet)
router.register("books", BooksViewSet)

urlpatterns = router.urls