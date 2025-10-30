# blog/serializers.py
from rest_framework import serializers
from .models import category, Post, Contact, AboutUs

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = category
        fields = '__all__'

class PostSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(queryset=category.objects.all())
    class Meta:
        model = Post
        fields = '__all__'
        read_only_fields = ['slug', 'user', 'created_at']
        
    def create(self, validated_data):
        # Automatically set the user if available in request context
        request = self.context.get('request')
        if request and hasattr(request, 'user') and request.user.is_authenticated:
            validated_data['user'] = request.user
        return super().create(validated_data)


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'

class AboutUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutUs
        fields = '__all__'
