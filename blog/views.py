from django.contrib.auth.models import User
from django.db.models.expressions import result
from django.http import JsonResponse
from django.shortcuts import render
from django.template.defaulttags import querystring
from psycopg2.extras import register_uuid
from rest_framework import viewsets, status
from rest_framework.mixins import CreateModelMixin
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

from blog.models import Blog, Comment


# def test(request):
#     a = request.GET.get("a")
#     return JsonResponse({1: 2})


# def sum_(req):
#     a = int(req.GET.get('a'))
#     b = int(req.GET.get('b'))
#     return JsonResponse({'result': a + b})

# def avg(req):
#     a = int(req.GET.get('a'))
#     b = int(req.GET.get('b'))
#     c = int(req.GET.get('c'))
#     result = (a + b + c) / 3
#     return JsonResponse({'result': result})

# def wine(req):
#     a = req.GET.get('a')
#     b = req.GET.get('b')
#     return JsonResponse({'result': a+b})

# def test(request):
#     print(request.__dict__)
# def blog_list(request):
#     header = request.GET.get("header")
#
#     result = Blog.objects
#     if header:
#         result = result.filter(header__icontains=header)
#     result = result.all()
#
#     print(result)
#     response = [{
#         "header": i.header,
#         "text": i.text,
#         "author": i.author.id,
#     } for i in result]
#     return JsonResponse({"result": response})

class BlogsViewSet(viewsets.ModelViewSet):
    def create(self, request, *args, **kwargs):
        title = request.data.get('title')
        content = request.data.get('content')
        author = request.data.get('author')
        author = User.objects.filter(username=author).first()
        result = Blog.objects.create(title=title, content=content, author=author)
        return Response(
            {
                'result': {
                    'id': result.id,
                    'title': result.title,
                    'content': result.content,
                    'author': result.author.id if result.author else None
                }
            }, status=status.HTTP_201_CREATED
        )

    def list(self, request, *args, **kwargs):
        title = request.GET.get("title")
        content = request.GET.get("content")
        author = request.GET.get("author")

        queryset = Blog.objects
        if title:
            queryset = queryset.filter(title__icontains=title)
        if content:
            queryset = queryset.filter(content__icontains=content)
        if author:
            queryset = queryset.filter(author__username__icontains=author)
        queryset = queryset.all()
        data = [
            {
                'id': i.id,
                'title': i.title,
                'content': i.content,
                'author': i.author_id
            } for i in queryset
        ]
        return Response({'result': data}, status=status.HTTP_200_OK)

    def retrieve(self, request, pk, *args, **kwargs):
        blog = Blog.objects.filter(id=pk).first()
        if not blog:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response({
            'result':
                {
                    'id': blog.id,
                    'title': blog.title,
                    'content': blog.content,
                    'author': blog.author.id if blog.author else None
                }
        }, status=status.HTTP_200_OK)

    def destroy(self, request, pk, *args, **kwargs):
        blog = Blog.objects.filter(id=pk).first()
        if not blog:
            return Response(status=status.HTTP_404_NOT_FOUND)
        blog.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def update(self,request, pk, *args, **kwargs):
        blog = Blog.objects.filter(id=pk).first()
        if not blog:
            return Response(status=status.HTTP_404_NOT_FOUND)

        blog.title = request.data.get('title')
        blog.content = request.data.get('content')
        blog.author_id = request.data.get('author_id')
        blog.save()
        return Response({
            'result':
                {
                    'id': blog.id,
                    'title': blog.title,
                    'content': blog.content,
                    'author': blog.author.id if blog.author else None
                }
        }, status=status.HTTP_200_OK)

    def partial_update(self,request, pk, *args, **kwargs):
        blog = Blog.objects.filter(id=pk).first()
        if not blog:
            return Response(status=status.HTTP_404_NOT_FOUND)

        title = request.data.get('title')
        if title:
            blog.title = title
        content = request.data.get('content')
        if content:
            blog.content = content
        author_id = request.data.get('author_id')
        if author_id:
            blog.author_id = author_id
        blog.save()
        return Response({
            'result':
                {
                    'id': blog.id,
                    'title': blog.title,
                    'content': blog.content,
                    'author': blog.author.id if blog.author else None
                }
        }, status=status.HTTP_200_OK)








class CommentsViewSet(viewsets.ModelViewSet):
    def create(self, request, *args, **kwargs):
        text = request.data.get('text')
        blog_id = request.data.get('blog_id')
        author = request.data.get('author')
        author = User.objects.filter(username=author).first()
        result = Comment.objects.create(text=text, blog_id=blog_id, author=author)
        return Response(
            {
                'id': result.id,
                'text': result.text,
                'blog': result.blog_id,
                'author': result.author.username if result.author else None
            }, status=status.HTTP_201_CREATED
        )

    def list(self, request, *args, **kwargs):
        text = request.GET.get('text')
        blog = request.GET.get('blog')
        author = request.GET.get('author')

        queryset = Comment.objects
        if text:
            queryset = queryset.filter(text__icontains=text)
        if blog:
            queryset = queryset.filter(blog__icontains=blog)
        if author:
            queryset = queryset.filter(author__username__icontains=author)
        queryset = queryset.all()
        data = [
            {
                'id': i.id,
                'text': i.text,
                'blog': i.blog_id,
                'author': i.author.username if i.author else None
            } for i in queryset
        ]
        return Response({'result': data}, status=status.HTTP_200_OK)

    def retrieve(self, request, pk, *args, **kwargs):
        blog = Comment.objects.filter(id=pk).first()
        if not blog:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response({
            'result':
                {
                    'id': blog.id,
                    'text': blog.text,
                    'blog': blog.blog.id if blog.blog else None,
                    'author': blog.author.id if blog.author else None
                }
        }, status=status.HTTP_200_OK)

    def destroy(self, request, pk, *args, **kwargs):
        blog = Comment.objects.filter(id=pk).first()
        if not blog:
            return Response(status=status.HTTP_404_NOT_FOUND)
        blog.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def update(self, request, pk, *args, **kwargs):
        blog = Comment.objects.filter(id=pk).first()
        if not blog:
            return Response(status=status.HTTP_404_NOT_FOUND)

        blog.text = request.data.get('text')
        blog.blog= request.data.get('blog_id')
        blog.author_id = request.data.get('author_id')
        blog.save()
        return Response({
            'result':
                {
                    'id': blog.id,
                    'text': blog.text,
                    'blog': blog.blog.id if blog.blog else None,
                    'author': blog.author.id if blog.author else None
                }
        }, status=status.HTTP_200_OK)

    def partial_update(self, request, pk, *args, **kwargs):
        blog = Comment.objects.filter(id=pk).first()
        if not blog:
            return Response(status=status.HTTP_404_NOT_FOUND)

        text = request.data.get('text')
        if text:
            blog.text = text
        blog_id = request.data.get('blog_id')
        if blog_id:
            blog.blog_id = blog.blog_id
        author_id = request.data.get('author_id')
        if author_id:
            blog.author_id = author_id
        blog.save()
        return Response({
            'result':
                {
                    'id': blog.id,
                    'text': blog.text,
                    'blog': blog.blog.id if blog.blog else None,
                    'author': blog.author.id if blog.author else None
                }
        }, status=status.HTTP_200_OK)
