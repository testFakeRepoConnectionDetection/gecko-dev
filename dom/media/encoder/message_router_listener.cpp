/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

namespace mozilla {

// Kafka topic this job subscribes to for message router.
constexpr char kSubscribeTopic[] = "ap.message.router.events";

int RunMessageRouterListener(const std::string& payload) {
  return SubscribeTopic(kSubscribeTopic, payload);
}

}  // namespace mozilla
