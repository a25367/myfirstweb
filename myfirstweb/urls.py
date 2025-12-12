"""
URL configuration for myfirstweb project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from django.urls import path
from django.contrib import admin
from firstapp.views import homepage, showpost

urlpatterns = [
    path("", homepage),
    path(
        "post/<slug:slug>/", showpost
    ),  # 把所有post/開頭的網址後面的字串都找出來,當作是第二個參數傳遞給showpost函式
    path("admin/", admin.site.urls),
]
