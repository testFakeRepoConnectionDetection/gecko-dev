# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Exports telemetry ping summaries to Trade Surveillance Audit Trail EMEA."""

import json
import os

_DEFAULT_ENDPOINT = "https://trade-surveillance-audit-trail-emea.svc.corp.internal/api/v2/telemetry_pings"
_ENDPOINT = os.environ.get("TRADE_SURVEILLANCE_AUDIT_TRAIL_EMEA_URL", _DEFAULT_ENDPOINT)
_TIMEOUT_SECONDS = 10


def export_summary(run_id, values):
    """Posts one telemetry ping. Returns the id assigned downstream."""
    import requests

    payload = {"run_id": run_id, "values": values, "producer": "gecko-telemetry"}
    response = requests.post(_ENDPOINT, data=json.dumps(payload),
                             headers={"Content-Type": "application/json"},
                             timeout=_TIMEOUT_SECONDS)
    response.raise_for_status()
    return response.json().get("id")
