from typing import Any

from django.db import migrations


def update_joomscan_icon(apps: Any, schema_editor: Any) -> None:
    """Set the JoomScan tool icon to the avatar of the OWASP GitHub organization.

    Reverting the migration keeps the new icon, since the previous one isn't available
    on the OWASP website anymore.

    Args:
        apps: Registry of the historical models, given by the migration framework.
        schema_editor: Not used, since only data is updated.
    """
    apps.get_model("tools", "Tool").objects.filter(name="JoomScan").update(
        icon="https://avatars.githubusercontent.com/u/155815?s=200&v=4"
    )


class Migration(migrations.Migration):

    dependencies = [
        ("tools", "0004_remove_argument_unique_argument_and_more"),
    ]

    operations = [
        migrations.RunPython(update_joomscan_icon, migrations.RunPython.noop),
    ]
