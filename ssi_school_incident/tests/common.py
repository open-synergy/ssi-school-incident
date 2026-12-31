# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).


def create_minimal_student(env, suffix):
    """Create a student with the smallest viable master data set.

    :param env: environment used to create the records
    :param suffix: text appended to every generated name and code so
        repeated calls never collide on a unique constraint
    :return: the created ``school_student`` record
    """
    grade_type = env["school_grade_type"].create(
        {
            "name": "Grade Type %s" % suffix,
            "code": "GT%s" % suffix,
        }
    )
    school = env["school"].create(
        {
            "name": "School %s" % suffix,
            "code": "SCH%s" % suffix,
            "grade_type_id": grade_type.id,
        }
    )
    contact = env["res.partner"].create({"name": "Student Contact %s" % suffix})
    return env["school_student"].create(
        {
            "name": "Student %s" % suffix,
            "code": "STU%s" % suffix,
            "contact_id": contact.id,
            "school_id": school.id,
        }
    )
