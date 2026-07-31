from django.db import models

class TodoList(models.Model):
    TYPE_CHECKLIST = 'checklist'
    TYPE_NOTE = 'note'
    TYPE_CHOICES = [(TYPE_CHECKLIST, 'Checklist'), (TYPE_NOTE, 'Note')]

    name = models.CharField(max_length=100, verbose_name="List name")
    list_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default=TYPE_CHECKLIST)
    note_content = models.TextField(blank=True, default='')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.name

class TodoItem(models.Model):
    todo_list = models.ForeignKey(TodoList, related_name='items', on_delete=models.CASCADE)
    text = models.CharField(max_length=255, verbose_name="Task")
    is_done = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.text

class TodoItemUpdate(models.Model):
    item = models.ForeignKey(TodoItem, related_name='updates', on_delete=models.CASCADE)
    text = models.TextField(verbose_name="Update content")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.item.text} – {self.created_at:%d.%m.%Y %H:%M}"