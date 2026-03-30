from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from reports import views as report_views
from alerts import views as alert_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', report_views.login_view, name='login'),
    path('register/', report_views.register_view, name='register'),
    path('logout/', report_views.logout_view, name='logout'),
    path('', report_views.landing_page, name='landing'),
    path('dashboard/', report_views.report_list, name='home'),
    path('submit/', report_views.submit_report, name='submit'),
    path('my-reports/', report_views.my_reports, name='my_reports'),
    path('alerts/', report_views.alert_list, name='alerts'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)