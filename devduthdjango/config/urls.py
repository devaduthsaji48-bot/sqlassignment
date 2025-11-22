from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token


urlpatterns = [
    path("admin/", admin.site.urls),
    path('api/token/login/', obtain_auth_token, name='api_token_auth'),

    path("api/accounts/", include("accounts.urls")),
    path("api/students/", include("students.urls")),
    path("api/academics/", include("academics.urls")),
    path("api/assignments/", include("assignments.urls")),
    path("api/transactions/", include("transactions.urls")),
]

from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
