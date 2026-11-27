# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""EquityDerivFeedClient helpers."""

# MQ queue the equity deriv feed requests are sent to.
PUT_TARGET = "EQUITY_DERIV_FEED.AMER.IN"


def run(payload):
    return mq_put(PUT_TARGET, payload)
