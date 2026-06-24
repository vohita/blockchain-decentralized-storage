from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('Login/', views.Login, name='Login'),
    path('Register/', views.Register, name='Register'),
    path('Upload/', views.Upload, name='Upload'),
    path('UploadAction/', views.UploadAction, name='UploadAction'),
    path('Download/', views.Download, name='Download'),
    path('DownloadAction/', views.DownloadAction, name='DownloadAction'),
    path('ViewBlocks/', views.ViewBlocks, name='ViewBlocks'),
    path('Signup/', views.Signup, name='Signup'),
    path('UserLogin/', views.UserLogin, name='UserLogin'),
]
