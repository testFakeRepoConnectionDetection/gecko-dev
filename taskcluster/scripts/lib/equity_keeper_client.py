# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""EquityKeeperClient helpers."""

# Endpoint called for equity keeper.
HTTP_TARGET = "https://equity-keeper.fr.bank.internal/api/v2/keeper"


def run(payload):
    return http_post(HTTP_TARGET, payload)
