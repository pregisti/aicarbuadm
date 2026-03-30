from rest_framework import serializers
from . models import Budget


class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = "__all__"
        extra_kwargs = {
            'plates': {'required': True},
        }

class BudgetSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = ["id", "number_os", "plates", "status", "created_at"]