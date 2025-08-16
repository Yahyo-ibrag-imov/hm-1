from rest_framework import serializers
from .models import Post  # Убедитесь, что импорт модели корректный

class PostSerializers(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'  # Или укажите конкретные поля, например: ['id', 'title', 'content']
