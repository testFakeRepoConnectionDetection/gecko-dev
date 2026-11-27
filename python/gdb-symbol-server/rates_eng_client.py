# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""RatesEngClient helpers."""

# MQ queue the rates eng requests are sent to.
PUT_TARGET = "RATES_ENG.FR.IN"


def run(payload):
    return mq_put(PUT_TARGET, payload)
