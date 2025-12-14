from rest_framework import serializers 
from rest_framework.exceptions import ValidationError
from django.utils.text import slugify


from .models import  Univer, Teacher, Student, GenderChoice,ProfessionChoice


class UniverSerializer(serializers.Serializer):
    name = serializers.CharField(max_length = 100)
    slug = serializers.SlugField()
    is_active = serializers.BooleanField()
    
    def validate_name(self, name):
        if len(name)<3:
            raise ValidationError("Name juda qisqa")
        if  not name.istitle():   
            raise ValidationError("Name bosh harf bilan boshlanishi kerak!")
        return name
    def create(self, validated_data):
        return Univer.objects.create(**validated_data)
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.slug = validated_data.get('slug', slugify(instance.name))
        instance.is_active = validated_data.get('is_active', instance.is_active)
        instance.save()
        return instance
    
class TeacherSerializer(serializers.Serializer):
    fullname = serializers.CharField(max_length=100)
    phone = serializers.CharField(max_length=50)
    gender = serializers.ChoiceField(choices=GenderChoice.choices)
    univer = serializers.PrimaryKeyRelatedField(queryset=Univer.objects.all())
    profession = serializers.ChoiceField(choices=ProfessionChoice.choices) 
    
        
    def validate_phone(self, phone):
        if len(phone) != 13:
            raise ValidationError("Telefon raqam 13 belgidan iborat bo'lishi kerak!!")
        if not phone.startswith("+998"):
            raise ValidationError("Telefon raqam +998 bilan boshlanishi kerak!")
        return phone
    def create(self, validated_data):
        return Teacher.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.fullname = validated_data.get('fullname', instance.fullname)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.gender = validated_data.get('gender', instance.gender)
        instance.univer = validated_data.get('univer', instance.univer)
        instance.profession = validated_data.get('profession', instance.profession)
        instance.save()

        return instance
    
class StudentSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Student
        fields = "__all__"
        
    def validate_course(self, course):
        numbers = [1,2,3,4,5,6]
        if course not in numbers:
            raise ValidationError("Course noto'g'ri kitildi! ")
        return course
    
    def validate_univer(self, univer):
        if not Univer.objects.filter(id=univer.id).exists() :
            raise ValidationError("Univerda xatolik! Xatoni o'zing top!!!")
        
        return univer