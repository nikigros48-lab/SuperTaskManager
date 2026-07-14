from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tasks/', include("apps.tasks.urls")),
    path("", include("apps.info.urls")),
    path("account/", include("apps.authorization.urls")),
]
