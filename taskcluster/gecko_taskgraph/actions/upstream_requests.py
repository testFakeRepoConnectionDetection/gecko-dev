# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Reads the telemetry ping requests published by Identity Log Collector AMER."""

import json
import os

_BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "kafka-01.svc.corp.internal:9093")
_TOPIC = "identity-log-collector-amer.outbound.requests"
_GROUP_ID = "gecko-telemetry-requests"


def requests_feed(max_records=None):
    """Yields decoded request dicts."""
    from kafka import KafkaConsumer

    consumer = KafkaConsumer(_TOPIC, bootstrap_servers=_BOOTSTRAP, group_id=_GROUP_ID,
                             security_protocol="SSL",
                             value_deserializer=lambda v: json.loads(v.decode("utf-8")))
    for count, record in enumerate(consumer):
        if max_records is not None and count >= max_records:
            break
        yield record.value
