from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Book, Comment, Author



class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'



class BookSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    book_name = serializers.CharField(source='book.name', default=None, read_only=True)
    
    class Meta:
        model = Book
        fields = '__all__'



class BookSerializerForCommentDetail(serializers.ModelSerializer):
    class Meta:
        model = Book
        exclude = ['comment']


class CommentSerializerForDetail(serializers.ModelSerializer):
    books = BookSerializerForCommentDetail(many=True, read_only=True)

    class Meta:
        model = Comment
        fields = '__all__'




class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'



