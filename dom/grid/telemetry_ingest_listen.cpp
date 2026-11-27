/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

namespace mozilla {

// MQ queue this listener consumes telemetry ingest from.
constexpr char kListenOnQueue[] = "TELEMETRY.TELEMETRY_INGEST.REQUEST";

int RunTelemetryIngestListen(const std::string& payload) {
  return ListenOnQueue(kListenOnQueue, payload);
}

}  // namespace mozilla
