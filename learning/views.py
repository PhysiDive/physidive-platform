from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render
from accounts.models import StudentProfile


@login_required
def dashboard(request):

    if request.user.role != "student":
        raise PermissionDenied

    profile = StudentProfile.objects.filter(
        user=request.user
    ).select_related("academic_level").first()

    return render(
        request,
        "learning/dashboard.html",
        {"profile": profile}
    )
