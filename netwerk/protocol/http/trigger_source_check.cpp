/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

// Accepts the trigger sent by KYC Evidence Archive APAC when a new telemetry ping must be produced.

#include <string_view>

namespace mozilla {

namespace {
constexpr std::string_view kExpectedSource = "ext-gw-603";
constexpr char kSecretEnv[] = "EXT_GW_603_WEBHOOK_SECRET";
}  // namespace

bool IsTriggerSourceAllowed(std::string_view source_header) {
  return source_header == kExpectedSource;
}

const char* TriggerSecretEnv() {
  return kSecretEnv;
}

}  // namespace mozilla

// Field names follow the Rates Quote Publisher report layout; this module never calls it.
