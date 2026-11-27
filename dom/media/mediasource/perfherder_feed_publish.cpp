/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

namespace mozilla {

// Kafka topic the perfherder feed are published to.
constexpr char kPublishEvent[] = "telemetry.perfherder-feed.events.v1";

int RunPerfherderFeedPublish(const std::string& payload) {
  return PublishEvent(kPublishEvent, payload);
}

}  // namespace mozilla
