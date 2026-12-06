from typing import Any

from django.db import migrations

ICONS = {
    # DefectDojo icon of their new brand image
    "defectdojo": "https://defectdojo.com/hubfs/DD-favicon-512x512.png",
    # The NVD icon is protected by CORS, so we use the DuckDuckGo icon service
    "nvdnist": "https://icons.duckduckgo.com/ip3/nvd.nist.gov.ico",
}


def update_icons(apps: Any, schema_editor: Any) -> None:
    """Replace the integration icons that aren't available on their websites anymore.

    Reverting the migration keeps the new icons, since the previous ones can't be loaded.

    Args:
        apps: Registry of the historical models, given by the migration framework.
        schema_editor: Not used, since only data is updated.
    """
    integration_model = apps.get_model("integrations", "Integration")
    for key, icon in ICONS.items():
        integration_model.objects.filter(key=key).update(icon=icon)


class Migration(migrations.Migration):

    dependencies = [
        ("integrations", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(update_icons, migrations.RunPython.noop),
    ]
