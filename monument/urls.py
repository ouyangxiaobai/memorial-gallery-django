"""monument URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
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
from django.urls import path, include
from index import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name="home"),
    path('list/', views.list, name="list"),
    path('cont/<int:id>', views.cont, name="cont"),
    path('cont_story/<int:id>', views.cont_story, name="cont_story"),
    path('cont_treashre/<int:id>', views.cont_treashre, name="cont_treashre"),
    path('display/<int:id>', views.display, name="display"),
    path('script/<int:id>', views.script, name="script"),
    path('open/', views.dispark, name="open"),
    path('traffic/', views.traffic, name="traffic"),
    path('introduce/', views.introduce, name="introduce"),
    path('know/', views.know, name="know"),
    path('story/', views.story, name="story"),
    path('message/', views.message, name="message"),
    path('comment/<int:id>', views.comment, name="comment"),
    path('comment_story/<int:id>', views.comment_story, name="comment_story"),
    path('comment_treasure/<int:id>', views.comment_treasure, name="comment_treasure"),
    path('abc/', include('index.urls')),
    path('login/', views.Login.as_view(), name="login"),
    path('quit', views.quit, name="quit")
]
