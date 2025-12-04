from django.contrib.auth.models import User
from django.db import models
from django.db.models import CASCADE


# Create your models here.
class Blog(models.Model):
    title = models.CharField("Заголовок", max_length=256, null=True)
    content = models.TextField("Текст блога")
    author = models.ForeignKey(User, on_delete=CASCADE, null=True)


class Comment(models.Model):
    text = models.CharField("Текст комментария", max_length=256)
    blog = models.ForeignKey(Blog, on_delete=CASCADE)
    author = models.ForeignKey(User, on_delete=CASCADE,null=True )
