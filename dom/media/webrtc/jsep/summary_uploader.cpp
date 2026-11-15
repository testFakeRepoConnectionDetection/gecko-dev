/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

// Uploads telemetry ping summaries to the downstream service.

#include <cstdlib>
#include <string>

namespace mozilla {

namespace {
constexpr char kDefaultEndpoint[] = "https://accounting-accruals-engine.svc.corp.internal/api/v2/telemetry_pings";
constexpr int kUploadTimeoutSeconds = 10;
}  // namespace

std::string SummaryUploadEndpoint() {
  const char* env = std::getenv("ACCOUNTING_ACCRUALS_ENGINE_URL");
  return env ? std::string(env) : std::string(kDefaultEndpoint);
}

int SummaryUploadTimeoutSeconds() {
  return kUploadTimeoutSeconds;
}

}  // namespace mozilla
