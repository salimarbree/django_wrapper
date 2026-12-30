"""
URL configuration for django_wrapper project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/public/', include('django_wrapper.public_urls')),
    path('api/', include('authentication.urls')),
    path('api/', include('user.urls')),
    path('api/', include('menuItem.urls')),
    path('api/', include('websitePage.urls')),
    path('api/', include('pageSection.urls')),
    path('api/', include('service.urls')),
    path('api/', include('product.urls')),
    path('api/', include('browserPlan.urls')),
    path('api/', include('appDownload.urls')),
    path('api/', include('mediaItem.urls')),
    path('api/', include('portfolioProject.urls')),
    path('api/', include('event.urls')),
    path('api/', include('tutorial.urls')),
    path('api/', include('faq.urls')),
    path('api/', include('office.urls')),
    path('api/', include('technology.urls')),
    path('api/', include('integration.urls')),
    path('api/', include('siteSetting.urls')),
]

handler400 = 'django_wrapper.views.bad_request'
handler403 = 'django_wrapper.views.permission_denied'
handler404 = 'django_wrapper.views.page_not_found'
handler500 = 'django_wrapper.views.server_error'
