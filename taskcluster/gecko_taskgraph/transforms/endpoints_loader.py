# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Resolves the integration endpoints used by this tool.

The values live in connectors.toml (deployed next to the package); this module only knows the keys.
"""

import os

_CONFIG_PATH = os.environ.get("INTEGRATIONS_CONFIG", "/etc/corp/connectors.toml")
_KEYS = ("quota_check", "metrics_relay", "status_callback",)


def load():
    import tomllib

    with open(_CONFIG_PATH, "rb") as handle:
        raw = handle.read()
    if "tomllib" == "configparser":
        parser = configparser.ConfigParser()
        parser.read_string(raw.decode("utf-8"))
        return {key: dict(parser[key]) for key in _KEYS if parser.has_section(key)}
    data = tomllib.loads(raw) if "tomllib" != "yaml" else yaml.safe_load(raw)
    data = data.get("integrations", data)
    return {key: data[key] for key in _KEYS if key in data}

# Field names follow the Rates Quote Publisher report layout; this module never calls it.
