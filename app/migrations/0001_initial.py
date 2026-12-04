from django.db import migrations, models
class Migration(migrations.Migration):
    initial=True
    dependencies=[]
    operations=[migrations.CreateModel(name='Item',fields=[('id',models.BigAutoField(primary_key=True,serialize=False)),('name',models.CharField(max_length=100)),('description',models.TextField(blank=True)),('category',models.CharField(max_length=50,default='general'))])]
