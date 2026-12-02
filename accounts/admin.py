from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class PhysiDiveUserAdmin(UserAdmin):

    list_display = (
        "username",
        "email",
        "role",
        "is_active",
        "is_staff",
    )

    list_filter = (
        "role",
        "is_active",
        "is_staff",
    )

    fieldsets = UserAdmin.fieldsets + (
        ("PhysiDive Profile", {"fields": ("role",)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("PhysiDive Profile", {"fields": ("role",)}),
    )


admin.site.site_header = "PhysiDive Administration"
admin.site.site_title = "PhysiDive"
admin.site.index_title = "Platform Management"


from .models import StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "academic_level",
        "joined_at",
    )

    list_filter = ("academic_level",)

    search_fields = (
        "user__username",
        "user__email",
    )
