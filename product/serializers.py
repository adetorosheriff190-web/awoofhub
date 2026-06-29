from rest_framework import serializers 


class DashSerializers(serializers.Serializer):
    Product_name = serializers.CharField()
    weight = serializers.IntegerField()

