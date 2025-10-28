from django.contrib import admin

from .models import CustomUser

# 管理画面にCustomUserを登録
class CustomUserAdmin(admin.ModelAdmin):
    # 管理画面で表示するカラム
    list_display = ('id', 'username', 'email', 'is_staff', 'is_active')
    # 検索ボックスで検索できる項目
    search_fields = ('username', 'email')
    # 並び替え順
    ordering = ('id',)

# 登録処理
admin.site.register(CustomUser, CustomUserAdmin)