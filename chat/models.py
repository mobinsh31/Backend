from django.db import models
from django.conf import settings


class Conversation(models.Model):
    """
    Direct negotiation thread OR group chat (up to 5000 members).
    """
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='conversations',
        verbose_name="Participants",
    )
    project = models.ForeignKey(
        'projects.Project',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='conversations',
        verbose_name="Associated Project",
    )
    hidden_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name='hidden_conversations',
        verbose_name="Hidden By Users",
    )

    # --- Group Chat Fields ---
    is_group = models.BooleanField(default=False, verbose_name="Is Group")
    title = models.CharField(max_length=120, blank=True, default="", verbose_name="Group Title")
    avatar = models.ImageField(
        upload_to='group_avatars/',
        null=True,
        blank=True,
        verbose_name="Group Avatar",
    )
    creator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_groups',
        verbose_name="Group Creator",
    )
    max_members = models.PositiveIntegerField(default=5000, verbose_name="Max Members")

    admins = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name='admin_groups',
        verbose_name="Group Admins",
    )
    muted_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name='muted_conversations',
        verbose_name="Muted By Users",
    )


    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']
        verbose_name = "Conversation"
        verbose_name_plural = "Conversations"

    def __str__(self):
        if self.is_group:
            return f"Group: {self.title or self.id}"
        user_names = ", ".join(self.participants.values_list('username', flat=True))
        if self.project:
            return f"Negotiation: {self.project.title} ({user_names})"
        return f"Chat: {user_names}"


class GroupInvitation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
    ]

    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name='invitations',
    )
    inviter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sent_group_invitations',
    )
    invitee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='received_group_invitations',
    )
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        inviter_name = self.inviter.username if self.inviter else "کاربر حذف شده"
        invitee_name = self.invitee.username if self.invitee else "کاربر حذف شده"
        return f"{inviter_name} -> {invitee_name} ({self.conversation.title}) [{self.status}]"


class Message(models.Model):
    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name='messages',
        verbose_name="Conversation",
    )
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sent_messages',
        verbose_name="Sender",
    )
    deleted_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name='deleted_messages',
        verbose_name="Deleted For Users",
    )
    content = models.TextField(verbose_name="Message Content")
    is_read = models.BooleanField(default=False, verbose_name="Read Status")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = "Message"
        verbose_name_plural = "Messages"

    def __str__(self):
        return f"{self.sender.username}: {self.content[:30]}"


class UserBlock(models.Model):
    blocker = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='blocked_users',
        verbose_name="Blocker",
    )
    blocked = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='blocked_by_users',
        verbose_name="Blocked User",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('blocker', 'blocked')
        verbose_name = "User Block"
        verbose_name_plural = "User Blocks"

    def __str__(self):
        sender_name = self.sender.username if self.sender else "کاربر حذف شده"
        return f"{sender_name}: {self.content[:30]}"
    