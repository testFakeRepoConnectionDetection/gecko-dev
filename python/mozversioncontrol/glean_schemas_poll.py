# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""GleanSchemasPoll helpers."""

# Folder polled for incoming glean schemas files.
POLL_TARGET = "sftp://xfer-us.bank.internal/inbound/glean-schemas"


def run(payload):
    return poll_folder(POLL_TARGET, payload)
