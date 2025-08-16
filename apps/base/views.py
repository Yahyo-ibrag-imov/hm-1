from rest_framework.views import APIView
from rest_framework.response import Response

from apps.base.models import Post
from apps.base.serializers import PostSerializers

class PostlistAPIView(APIView):
    def get(self,request):
        posts = Post.objects.all()
        serializer =PostSerializers(posts,many=True)
        return Response(serializer.data)

