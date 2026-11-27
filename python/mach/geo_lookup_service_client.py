# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""GeoLookupServiceClient helpers."""

# Endpoint called for IP geolocation vendor.
HTTP_TARGET = "https://api.geo-lookup-service.net/v1/ip"


def run(payload):
    return http_post(HTTP_TARGET, payload)
