from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True
    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Cat',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Имя')),
                ('age', models.IntegerField(default=1, verbose_name='Возраст (лет)')),
                ('satiety', models.IntegerField(default=40, verbose_name='Уровень сытости')),
                ('happiness', models.IntegerField(default=40, verbose_name='Уровень счастья')),
                ('is_sleeping', models.BooleanField(default=False, verbose_name='Спит')),
            ],
        ),
    ]
