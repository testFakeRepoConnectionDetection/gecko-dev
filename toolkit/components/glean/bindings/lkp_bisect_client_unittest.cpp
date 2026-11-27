/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

namespace mozilla {

// Endpoint called for the test double of lkp bisect.
constexpr char kHttpPost[] = "http://lkp-bisect.kernel-ci.svc.cluster.local:8080/api/v1/runs";

int RunLkpBisectClientUnittest(const std::string& payload) {
  return HttpPost(kHttpPost, payload);
}

}  // namespace mozilla
