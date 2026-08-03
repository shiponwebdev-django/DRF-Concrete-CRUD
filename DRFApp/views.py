from django.shortcuts import render

from . models import Concrete
from .serializer import ConcreteSeializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

class Concrete_list_create(ListCreateAPIView):

    queryset = Concrete.objects.all()

    serializer_class = ConcreteSeializer

    


class Concrete_Retrieve_Update_Destroy( RetrieveUpdateDestroyAPIView):

    queryset = Concrete.objects.all()

    serializer_class = ConcreteSeializer
