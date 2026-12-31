# Activate Academic Alert Level

> **Module:** `ssi_school_incident`\
> **Model:** `school_academic_alert_level`\
> **Menu:** School > Configuration > Incident > Academic Alert Levels\
> **Actor:** user in group _Manager (Principal)_\
> **Active:** `false` → `true`\
> **Requires:** `01-create`

## Pre-Condition

- None.

## Flow

1. Open the **School > Configuration > Incident > Academic Alert Levels** menu.
2. Enable the **Archived** filter in the search bar.
3. Select one or more records to reactivate (check the checkbox).
4. Click **Action** > **Unarchive**.

## Post-Condition

- The records are restored and appear again in the default list view.
- The Academic Alert Levels are included again in the next Evaluate run of a School
  Academic Alert.
