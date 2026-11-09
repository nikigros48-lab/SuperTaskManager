from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tasks/', include("apps.tasks.urls")),
    path("", include("apps.info.urls")),
    path("account/", include("apps.authorization.urls")),
]

urlpatterns += [
    path("api/", include("apps.tasks.api.urls")),
    path('api/auth/', include('rest_framework.urls')),
]