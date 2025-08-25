from BOOKS.models import BOOKLIB
from rest_framework import serializers
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=BOOKLIB
        fields='__all__'