/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

namespace mozilla {

// MQ queue the deposits engine requests are sent to.
constexpr char kMqPut[] = "DEPOSITS_ENGINE.US.IN";

int RunDepositsEngineClient(const std::string& payload) {
  return MqPut(kMqPut, payload);
}

}  // namespace mozilla
