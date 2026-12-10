# Mosyle Business API Documentation

> **Unofficial mirror.** Not affiliated with or endorsed by Mosyle. The content is © Mosyle; this repo is a Markdown copy for easier reading and search. The official docs are in the Mosyle Business admin UI.

**Version 2026.12.10** (date-based; captured 2026-12-10)

Extracted from the Mosyle Business admin UI (Organization → Integrations → Mosyle API Integration → “check our documentation”).

- Source endpoint: `https://businessapi.mosyle.com/v1` (logs stream: `https://businessapilogs.mosyle.com/v1`)
- Auth: JWT bearer token; obtain via `POST /v1/login` (see [First Steps](docs/01-first-steps.md)).
- Postman/Insomnia sample: `https://mybusiness.mosyle.com/downloads/api-docs/API%20Business.json` (requires an admin login).
- 33 articles.
- License: the docs are © Mosyle. The scripts in `scripts/` are MIT (see `scripts/LICENSE`).
- Changes between captures: see [CHANGELOG](https://github.com/StableEnough/mosyle-business-api-docs/blob/main/CHANGELOG.md).

## Contents

### Getting Started

- [First Steps - How to make a Request using the API](docs/01-first-steps.md) _(article 4)_

### Devices

- [Devices Operations - List Devices](docs/02-devices-list.md) _(article 18)_
- [Devices Operations - Update Devices](docs/03-devices-update.md) _(article 6)_
- [Devices Operations - Shutdown Devices](docs/04-devices-shutdown.md) _(article 7)_
- [Devices Operations - Restart Devices](docs/05-devices-restart.md) _(article 8)_
- [Devices Operations - Wipe Devices](docs/06-devices-wipe.md) _(article 37)_
- [Devices Operations - Assign Devices](docs/07-devices-assign.md) _(article 27)_
- [Devices Operations - Unassign Devices](docs/08-devices-unassign.md) _(article 38)_
- [Devices Operations - Lock Devices](docs/09-devices-lock.md) _(article 40)_
- [Devices Operations - Lost Mode (iOS only)](docs/10-devices-lost-mode-ios.md) _(article 34)_
- [Devices Operations - Activation Lock](docs/11-devices-activation-lock.md) _(article 51)_
- [Devices Operations - Custom Variables](docs/12-devices-custom-variables.md) _(article 32)_
- [Devices Operations - List Custom Device Attributes](docs/13-devices-custom-attrs-list.md) _(article 43)_
- [Devices Operations - Create Custom Device Attributes](docs/14-devices-custom-attrs-create.md) _(article 44)_
- [Devices Operations - Assign Custom Device Attributes](docs/15-devices-custom-attrs-assign.md) _(article 45)_
- [Devices Operations - Update Custom Device Attributes](docs/16-devices-custom-attrs-update.md) _(article 46)_
- [Devices Operations - Remove Custom Device Attributes](docs/17-devices-custom-attrs-remove.md) _(article 48)_
- [Devices Operations - Delete Custom Device Attributes](docs/18-devices-custom-attrs-delete.md) _(article 50)_

### Users

- [Users Operations - List Users](docs/19-users-list.md) _(article 19)_
- [Users Operations - Create Users](docs/20-users-create.md) _(article 21)_
- [Users Operations - Update Users](docs/21-users-update.md) _(article 20)_

### User Groups

- [User Groups Operations - List User Groups](docs/22-user-groups-list.md) _(article 22)_
- [User Groups Operations - Create User Groups](docs/23-user-groups-create.md) _(article 23)_
- [User Groups Operations - Update User Groups](docs/24-user-groups-update.md) _(article 24)_
- [User Groups Operations - Add Users](docs/25-user-groups-add-users.md) _(article 25)_
- [User Groups Operations - Remove Users](docs/26-user-groups-remove-users.md) _(article 26)_

### Device Groups

- [Device Groups Operations - List Device Groups](docs/27-device-groups-list.md) _(article 33)_
- [Device Groups Operations - Get Info](docs/28-device-groups-get-info.md) _(article 35)_
- [Device Groups Operations - Add / Remove Device](docs/29-device-groups-add-remove-device.md) _(article 36)_

### Action Logs

- [Action Logs - List](docs/30-action-logs-list.md) _(article 39)_

### Cisco ISE

- [Cisco ISE - Add and Remove Devices (Cisco ISE)](docs/31-cisco-ise-add-remove.md) _(article 52)_
- [Cisco ISE - List Devices (Cisco ISE)](docs/32-cisco-ise-list.md) _(article 53)_

### Mosyle Logs Stream

- [Mosyle Logs Stream - Mosyle Logs Stream](docs/33-mosyle-logs-stream.md) _(article 47)_
