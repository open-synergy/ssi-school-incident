# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger

from .common import create_minimal_student


@tagged("post_install", "-at_install")
class TestSchoolAcademicAlertLevel(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Scenario tests for the ``school_academic_alert_level`` master data.

    Covers creating, editing and deleting an Academic Alert Level,
    including its warning color and the Python Code that decides whether
    the level triggers.
    """

    def test_school_academic_alert_level(self):
        """Run every ``school_academic_alert_level`` scenario from YAML.

        Scenarios are declared in
        ``test_data_school_academic_alert_level.yaml``.
        """
        self.run_yaml_scenario("test_data_school_academic_alert_level.yaml")

    def test_unlink_referenced_level_is_rejected(self):
        """Reject deleting an Academic Alert Level that an alert uses.

        Pure Python -- trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the error types ``expect_error`` understands).
        """
        student = create_minimal_student(self.env, "DELLVL")
        level = self.env["school_academic_alert_level"].create(
            {
                "name": "Referenced Level",
                "code": "LVL-DEL-REF",
                "color": "yellow",
                "python_code": "result = False",
            }
        )
        alert = self.env["school_academic_alert"].create({"student_id": student.id})
        alert.write({"alert_level_id": level.id})
        alert.flush()

        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError):
            level.unlink()
