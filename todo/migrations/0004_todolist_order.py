from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('todo', '0003_todolist_list_type_todolist_note_content'),
    ]

    operations = [
        migrations.AddField(
            model_name='todolist',
            name='order',
            field=models.IntegerField(default=0),
        ),
    ]
