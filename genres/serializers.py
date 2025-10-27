from rest_framework import serializers
from genres.models import Genre

class GenreSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Genre
        fields = '__all__' #aqui informa quais campos, com __all__ aparece tudo que tem no model
