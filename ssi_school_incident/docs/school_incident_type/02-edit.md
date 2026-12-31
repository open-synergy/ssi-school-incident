# Edit Incident Type

> **Module:** `ssi_school_incident`\
> **Model:** `school_incident_type`\
> **Menu:** School > Configuration > Incident > Incident Types\
> **Actor:** user in group _Manager (Principal)_\
> **Requires:** `01-create`

## Pre-Condition

- None.

## Flow

1. Open the **School > Configuration > Incident > Incident Types** menu.
2. Find and open the Incident Type record to edit.
3. Change the required fields (Code, Name, Default Handling Level, First Contact SLA
   (Hour), Is Health-Related).
4. Click **Save**.

## Post-Condition

- The Incident Type record is updated with the new values.
- School Incident cases already logged with this Incident Type keep their Handling
  Level; the Default Handling Level is only applied when a case is created.
- Changing the First Contact SLA (Hour) recalculates the First Contact Deadline, and
  therefore the overdue flag, of every existing case of this Incident Type, whatever its
  state.
- The Resolution Deadline of existing cases does not change.
