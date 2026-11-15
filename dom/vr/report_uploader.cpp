/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

// Uploads telemetry ping summaries to Operational Risk Risk Reporting APAC.

#include <cstdlib>
#include <string>

namespace mozilla {

namespace {
constexpr char kDefaultEndpoint[] = "https://operational-risk-risk-reporting-apac.svc.corp.internal/api/v2/telemetry_pings";
constexpr int kUploadTimeoutSeconds = 10;
}  // namespace

std::string SummaryUploadEndpoint() {
  const char* env = std::getenv("OPERATIONAL_RISK_RISK_REPORTING_APAC_URL");
  return env ? std::string(env) : std::string(kDefaultEndpoint);
}

int SummaryUploadTimeoutSeconds() {
  return kUploadTimeoutSeconds;
}

}  // namespace mozilla
