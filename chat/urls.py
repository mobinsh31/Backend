from django.urls import path
from . import views

urlpatterns = [
    path("conversations/", views.ConversationListView.as_view(), name="chat-conversations"),
    path("conversations/<int:pk>/", views.ConversationDetailView.as_view(), name="chat-conversation-detail"),
    path("conversations/<int:conversation_id>/messages/", views.MessageListCreateView.as_view(), name="chat-messages"),
    path("conversations/<int:conversation_id>/messages/<int:message_id>/", views.MessageDeleteView.as_view(), name="chat-message-delete"),
    path("conversations/<int:conversation_id>/read/", views.MarkMessagesReadView.as_view(), name="chat-mark-read"),
    path("unread-count/", views.TotalUnreadCountView.as_view(), name="chat-unread-count"),
    path("users/<int:user_id>/block/", views.BlockUserView.as_view(), name="chat-block-user"),
    path("groups/", views.GroupCreateView.as_view(), name="chat-group-create"),
    path("groups/<int:conversation_id>/invite/", views.GroupInviteView.as_view(), name="chat-group-invite"),
    path("groups/<int:conversation_id>/leave/", views.GroupLeaveView.as_view(), name="chat-group-leave"),
    path("groups/invitations/<int:invitation_id>/respond/", views.GroupInvitationRespondView.as_view(), name="chat-group-invitation-respond"),
    path("conversations/<int:conversation_id>/mute/", views.ConversationMuteView.as_view(), name="chat-conversation-mute"),
    path("groups/<int:conversation_id>/members/<int:user_id>/remove/", views.GroupRemoveMemberView.as_view(), name="chat-group-remove-member"),
    path("groups/<int:conversation_id>/members/<int:user_id>/admin/", views.GroupToggleAdminView.as_view(), name="chat-group-toggle-admin"),

]
