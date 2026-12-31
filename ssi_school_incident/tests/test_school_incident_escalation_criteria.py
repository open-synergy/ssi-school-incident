# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger

from .common import create_minimal_student


@tagged("post_install", "-at_install")
class TestSchoolIncidentEscalationCriteria(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Scenario tests for ``school_incident_escalation_criteria``.

    Covers creating, editing and deleting an Escalation Criteria,
    including the Target Level that ``action_escalate`` matches the
    requested handling tier against.
    """

    def test_school_incident_escalation_criteria(self):
        """Run every ``school_incident_escalation_criteria`` scenario.

        Scenarios are declared in
        ``test_data_school_incident_escalation_criteria.yaml``.
        """
        self.run_yaml_scenario("test_data_school_incident_escalation_criteria.yaml")

    def test_unlink_referenced_criteria_is_rejected(self):
        """Reject deleting an Escalation Criteria that an incident uses.

        Pure Python -- trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the error types ``expect_error`` understands).
        """
        student = create_minimal_student(self.env, "DELCRT")
        incident_type = self.env["school_incident_type"].create(
            {"name": "Delete Criteria Case", "code": "INCTYPE-DELCRT"}
        )
        criteria = self.env["school_incident_escalation_criteria"].create(
            {
                "name": "Referenced Criteria",
                "code": "ESC-DEL-REF",
                "target_level": "level_2",
            }
        )
        incident = self.env["school_incident"].create(
            {
                "student_id": student.id,
                "incident_type_id": incident_type.id,
                "description": "Case used to verify the delete restriction.",
            }
        )
        incident.write({"escalation_criteria_ids": [(6, 0, criteria.ids)]})
        incident.flush()

        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError):
            criteria.unlink()
