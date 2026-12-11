from django.db import migrations
from django.db import models


class Migration(migrations.Migration):
    dependencies = [("data_browser", "0013_view_admin_site")]

    operations = [
        migrations.AddField(
            model_name="view",
            name="public_secret",
            field=models.CharField(blank=True, default="", max_length=64),
        )
    ]
