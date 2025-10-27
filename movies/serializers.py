from rest_framework import serializers
from django.db.models import Avg
from genres.serializers import GenreSerializer
from actors.serializers import ActorSerializer
from movies.models import Movies


class MovieSerializer(serializers.ModelSerializer):

    class Meta:
        model = Movies
        fields = '__all__'

    def validate_release_date(self, value):
        if value.year < 1900:
            raise serializers.ValidationError('Data de lançamento não pode ser anterior a 1990')
        return value

    def validate_resume(self, value):
        if len(value) > 2000:
            raise serializers.ValidationError('Resumo nçao deve ser maior que 200 caracteres')
        return value


class MovieDetailSerializer(serializers.ModelSerializer):
    genre = GenreSerializer()
    actors = ActorSerializer(many=True)
    rate = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Movies
        fields = ['id', 'title', 'genre', 'actors', 'release_date', 'rate', 'resume']

    def get_rate(self, obj):
        rate = obj.reviews.aggregate(Avg('stars'))['stars_avg']
        if rate:
            return round(rate, 1)
        return None
