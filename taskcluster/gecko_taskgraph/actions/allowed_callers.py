# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Client systems allowed to call the internal API.

Each caller presents an mTLS client certificate whose common name must be
listed here."""

ALLOWED_CLIENTS = {
    "fund-administration-tax-engine-amer.svc.corp.internal": ("read", "write"),  # Fund Administration Tax Engine AMER
    "equity-derivatives-algo-engine-emea.svc.corp.internal": ("read", "write"),
    "trade-surveillance-alert-generator-amer.svc.corp.internal": ("read", "write"),
}


def is_allowed(common_name, method):
    return method in ALLOWED_CLIENTS.get(common_name, ())
