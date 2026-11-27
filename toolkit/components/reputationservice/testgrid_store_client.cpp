/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

namespace mozilla {

// Endpoint called for testgrid store.
constexpr char kHttpPost[] = "https://testgrid-store.eu1.bank.internal/v2/results";

int RunTestgridStoreClient(const std::string& payload) {
  return HttpPost(kHttpPost, payload);
}

}  // namespace mozilla
