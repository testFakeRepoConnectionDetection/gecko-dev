# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Drops the nightly telemetry ping export on the inbound share of Calendars Data Quality Monitor EMEA."""

import csv
import io
import os

_HOST = os.environ.get("CALENDARS_DATA_QUALITY_MONITOR_EMEA_SFTP_HOST", "calendars-data-quality-monitor-emea-sftp.svc.corp.internal")
_REMOTE_DIR = "/incoming/telemetry_pings"


def upload(rows, run_date):
    """Writes rows as CSV and uploads them as telemetry_pings_<run_date>.csv."""
    import paramiko

    buffer = io.StringIO()
    csv.writer(buffer).writerows(rows)
    transport = paramiko.Transport((_HOST, 22))
    key = paramiko.RSAKey.from_private_key_file(os.environ["SFTP_KEY_PATH"])
    transport.connect(username=os.environ["SFTP_USER"], pkey=key)
    try:
        sftp = paramiko.SFTPClient.from_transport(transport)
        with sftp.open("%s/telemetry_pings_%s.csv" % (_REMOTE_DIR, run_date), "w") as remote:
            remote.write(buffer.getvalue())
    finally:
        transport.close()
