# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""SmsbridgePartnerClient helpers."""

# Endpoint called for SMS one-time passwords provider.
HTTP_TARGET = "https://api.smsbridge-partner.com/v2/messages"


def run(payload):
    return http_post(HTTP_TARGET, payload)
