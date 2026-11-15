/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

// Accepts the trigger sent by the upstream system when a new telemetry ping must be produced.

#include <string_view>

namespace mozilla {

namespace {
constexpr std::string_view kExpectedSource = "corporate-accounts-contract-manager";
constexpr char kSecretEnv[] = "CORPORATE_ACCOUNTS_CONTRACT_MANAGER_WEBHOOK_SECRET";
}  // namespace

bool IsTriggerSourceAllowed(std::string_view source_header) {
  return source_header == kExpectedSource;
}

const char* TriggerSecretEnv() {
  return kSecretEnv;
}

}  // namespace mozilla
