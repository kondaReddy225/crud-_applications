from rest_framework import serializers
from BOOKS.models import BOOKLIB
from rest_framework.exceptions import ValidationError
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=BOOKLIB
        fields='__all__'
    def validate(self,validated_data): 
        if validated_data['Publicatonyear']<0:
            raise ValidationError('negative values are not accepted')
        if validated_data['Bookname']<3:
            raise ValidationError('bookname should having greater than 3')
        return validated_data
