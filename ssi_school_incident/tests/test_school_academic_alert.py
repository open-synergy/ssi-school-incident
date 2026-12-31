# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged

from .common import create_minimal_student


@tagged("post_install", "-at_install")
class TestSchoolAcademicAlert(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Scenario tests for ``school_academic_alert``.

    Covers the Draft -> Confirm -> Approve -> Open -> Done approval
    workflow, the Three-Color evaluation against
    ``school_academic_alert_level``, the ``student_id`` onchange that
    derives the homeroom class, and the guards protecting
    ``action_evaluate`` and ``action_create_incident``.
    """

    def test_school_academic_alert(self):
        """Run every ``school_academic_alert`` scenario from YAML.

        Includes the workflow, evaluation, onchange and negative-path
        scenarios declared in
        ``test_data_school_academic_alert.yaml``.
        """
        self.run_yaml_scenario("test_data_school_academic_alert.yaml")

    def test_read_all_fields_includes_open_ok(self):
        """Read every field without failing and expose ``open_ok``.

        Pure Python -- trigger P1 (L-01: the return value of ``read()``
        cannot be asserted from a scenario).
        """
        student = create_minimal_student(self.env, "RDALT")
        document = self.env["school_academic_alert"].create({"student_id": student.id})
        data = document.read()[0]

        self.assertIn("open_ok", data)
