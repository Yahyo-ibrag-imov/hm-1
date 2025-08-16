from django.db import models

class Post(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name='загаловок'
    )
    description = models.TextField(
        verbose_name='отписаня'
    )
    image = models.ImageField(
        upload_to="post",
        verbose_name='фото'
    )
    release_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name='дата создание'
    )

    def __str__(self):
        return self.title
    
    class Mate:
        verbose_name = 'пост'
        verbose_name_plural = 'посты'

# Create your models here.
