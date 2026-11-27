# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""EsqlPlannerClient helpers."""

# Reads esql planner from the shared database.
QUERY_TARGET = "SELECT RUN_ID, STATUS FROM ESQL_PLANNER.RUN_SUMMARY WHERE FINISHED_AT > ?"


def run(payload):
    return run_query(QUERY_TARGET, payload)
