from django.db import migrations, models


def seed_support_needs(apps, schema_editor):
    SupportNeed = apps.get_model("school_data", "SupportNeed")
    defaults = [
        ("TEA", "Transtorno do Espectro Autista (TEA)", 10),
        ("TDAH", "Transtorno de Déficit de Atenção e Hiperatividade (TDAH)", 20),
        ("LEARNING", "Dificuldades de aprendizagem", 30),
    ]
    for code, name, order in defaults:
        SupportNeed.objects.get_or_create(
            code=code,
            defaults={"name": name, "sort_order": order, "is_active": True},
        )


def unseed_support_needs(apps, schema_editor):
    SupportNeed = apps.get_model("school_data", "SupportNeed")
    SupportNeed.objects.filter(code__in=["TEA", "TDAH", "LEARNING"]).delete()


class Migration(migrations.Migration):
    dependencies = [("school_data", "0004_alter_classroom_grade")]

    operations = [
        migrations.CreateModel(
            name="SupportNeed",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("code", models.CharField(max_length=40, unique=True, verbose_name="código")),
                ("name", models.CharField(max_length=150, verbose_name="necessidade de apoio")),
                ("description", models.TextField(blank=True, verbose_name="descrição")),
                ("is_active", models.BooleanField(default=True, verbose_name="ativa")),
                ("sort_order", models.PositiveSmallIntegerField(default=0, verbose_name="ordem")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "verbose_name": "Necessidade de apoio",
                "verbose_name_plural": "Necessidades de apoio",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.RunPython(seed_support_needs, unseed_support_needs),
    ]
