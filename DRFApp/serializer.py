from .models import Concrete
from rest_framework import serializers

class ConcreteSeializer(serializers.ModelSerializer):

    class Meta:
        model = Concrete
        fields =['id', 'name','job_position','Exprience','address']
