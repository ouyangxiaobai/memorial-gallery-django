from django.urls import path, include
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
                  path('list_back/', views.list_back, name="list_back"),
                  path('list_add', views.List_ADD.as_view(), name="list_add"),
                  path('list_edit/<int:id>', views.List_Edit.as_view(), name="list_edit"),
                  path('list_show/<int:id>', views.list_show, name="list_show"),
                  path('list_comment/', views.list_comment, name="comment_back"),
                  path('story_comment/', views.story_comment, name="story_comment"),
                  path('treasure_comment/', views.treasure_comment, name="treasure_comment"),
                  path('comment_del/<int:id>', views.comment_del, name="comment_del"),
                  path('comment_story_del/<int:id>', views.comment_story_del, name="comment_story_del"),
                  path('comment_treasure_del/<int:id>', views.comment_treasure_del, name="comment_treasure_del"),
                  path('story_back/', views.story_back, name="story_back"),
                  path('story_add', views.Story_ADD.as_view(), name="story_add"),
                  path('story_show/<int:id>', views.stroy_show, name="story_show"),
                  path('story_edit/<int:id>', views.Story_Edit.as_view(), name="story_edit"),
                  path('del_story/<int:id>', views.del_story, name="del_story"),
                  path('del_list/<int:id>', views.del_list, name="del_list"),
                  path('del_treasure/<int:id>', views.del_treasure, name="del_treasure"),
                  path('display_bage', views.display_bage, name="display_bage"),
                  path('treasure_bage', views.treasure_bage, name="treasure_bage"),
                  path('treasure_add', views.Treasure_ADD.as_view(), name="treasure_add"),
                  path('treasure_show/<int:id>', views.treasure_show, name="treasure_show"),
                  path('treasure_edit/<int:id>', views.Treasure_Edit.as_view(), name="treasure_edit"),
                  path('display_add', views.Display_ADD.as_view(), name="display_add"),
                  path('message_bage', views.message_bage, name="message_bage"),
                  path('setting', views.Setting.as_view(), name="setting"),
                  path('profile', views.Profile.as_view(), name="profile"),
                  path('edit_pwd', views.Edit_Pwd.as_view(), name="edit_pwd")
              ] + static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS)
