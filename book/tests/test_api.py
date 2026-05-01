from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User

from models import Comment
from serializers import CommentSerializer





class CommentTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='shoha', password='123')
        self.comment1 = Comment.objects.create(name='Good', duration=2)
        self.comment2 = Comment.objects.create(name='Great', duration=3)
        self.comment3 = Comment.objects.create(name='Follow', duration=4)


    def test_is_not_authenticated(self):
        url = reverse('Comment-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

   
    def test_get_all_comments(self):
        self.client.force_login(self.user)

        url = reverse('Comment-list')
        response = self.client.get(url)
        comments = Comment.objects.all()
        serializer = CommentSerializer(comments, many=True)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    
    def test_get_one_comment(self):
        self.client.force_login(self.user)

        url = reverse('Comment-detail', args=[self.comment1.id])
        response = self.client.get(url)
        serializer = CommentSerializer(self.comment1)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)