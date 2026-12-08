from django.contrib import admin
   from django.urls import path, include
   from django.conf import settings
   from django.conf.urls.static import static
   from rest_framework_simplejwt.views import TokenRefreshView

   urlpatterns = [
       path("admin/", admin.site.urls),
       path("api/auth/", include("accounts.urls")),
       path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
       path("api/assets/", include("assets.urls")),
       path("api/incidents/", include("incidents.urls")),
       path("api/vulnerabilities/", include("vulnerabilities.urls")),
       path("api/reports/", include("reports.urls")),
   ]

   if settings.DEBUG:
       urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)