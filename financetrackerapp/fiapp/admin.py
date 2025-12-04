from django.contrib import admin
from .models import MonthlyReward

@admin.register(MonthlyReward)
class MonthlyRewardAdmin(admin.ModelAdmin):
    list_display = ("month", "saved_amount", "reward_item", "created_at")
    list_filter = ("month", "reward_item")
    search_fields = ("month", "reward_item")

