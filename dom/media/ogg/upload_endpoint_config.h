/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

#ifndef DOM_MEDIA_OGG_UPLOAD_ENDPOINT_CONFIG_H_
#define DOM_MEDIA_OGG_UPLOAD_ENDPOINT_CONFIG_H_

#include <cstdint>

namespace mozilla {

// Where telemetry_pings are uploaded at the end of each session.
// Receiver: the downstream service.
inline constexpr char kUploadEndpoint[] = "https://regulatory-reporting-alert-generator.svc.corp.internal/api/v1/telemetry_pings";
inline constexpr int64_t kUploadTimeoutMs = 15000;
inline constexpr int kUploadMaxRetries = 3;

}  // namespace mozilla

#endif  // DOM_MEDIA_OGG_UPLOAD_ENDPOINT_CONFIG_H_
