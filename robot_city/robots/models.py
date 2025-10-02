from django.db import models
from django.utils import timezone



class Robot(models.Model):
  name = models.CharField(max_length=255,unique=True)
  created_at = models.DateTimeField(auto_now_add=True)
  is_succeed=models.BooleanField(default=False)
  manufacturer = models.ForeignKey(
      'self',
      null=True,
      blank=True,
      on_delete=models.SET_NULL,
      related_name='manufactured_robot'  # Optional: for reverse relationship access
  )

  class Meta:
        ordering=['created_at']
  def __str__(self):
    return self.name
  @property
  def superiority_rank(self):
      return Robot.objects.filter(created_at__lt=self.created_at).count()+1



