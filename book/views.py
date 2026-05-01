from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated



from .models import Book, Comment, Author
from .serializers import BookSerializer, CommentSerializer,CommentSerializerForDetail, AuthorSerializer





class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all().prefetch_related('books')
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.kwargs.get('pk'):
            return CommentSerializerForDetail
        else:
            return CommentSerializer
    







class BookViewSet(ModelViewSet):
    queryset = Book.objects.all().prefetch_related('comment').select_related('author').defer('bio')
    serializer_class = BookSerializer


    

class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

    




