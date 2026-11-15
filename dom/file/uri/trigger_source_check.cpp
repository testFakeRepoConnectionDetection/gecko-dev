/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

// Accepts the trigger sent by Instant Payments Fees Calculator EMEA when a new telemetry ping must be produced.

#include <string_view>

namespace mozilla {

namespace {
constexpr std::string_view kExpectedSource = "instant-payments-fees-calculator-emea";
constexpr char kSecretEnv[] = "INSTANT_PAYMENTS_FEES_CALCULATOR_EMEA_WEBHOOK_SECRET";
}  // namespace

bool IsTriggerSourceAllowed(std::string_view source_header) {
  return source_header == kExpectedSource;
}

const char* TriggerSecretEnv() {
  return kSecretEnv;
}

}  // namespace mozilla
