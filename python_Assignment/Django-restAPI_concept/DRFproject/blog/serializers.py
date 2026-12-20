from rest_framework import serializers
from .models import blog_model

class post_serial(serializers.ModelSerializer):
    created_by= serializers.CharField(source="created_by.username",read_only=True)
    class Meta:
        model=blog_model
        fields= '__all__'
        read_only_fields=['created_by']

    def create(self,validated_data):
        validated_data['created_by']=self.context['request'].user
        return blog_model.objects.create(**validated_data)

