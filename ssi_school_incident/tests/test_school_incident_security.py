# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolIncidentSecurity(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Scenario tests for the security groups and rules of this module.

    Covers the data ownership groups and record rules of the three
    transactional models, the Incident workflow group chain, and who may
    approve a ``school_incident``.
    """

    def test_school_incident_security(self):
        """Run every security scenario from YAML.

        Scenarios are declared in
        ``test_data_school_incident_security.yaml``.
        """
        self.run_yaml_scenario("test_data_school_incident_security.yaml")
