# Devices Operations - List Devices

When you access the Mosyle API endpoint **/devices** passing the value **list** through the parameter **operation** you will list all devices.

You can pass an additional parameter to filter your search or change the result.

Available options:

| Key | Type | Required | Description |
|---|---|---|---|
| os | enum ('ios', 'mac', 'tvos', 'visionos') | _Required_ | Operational system |
| deviceudids | array[string] | _Optional_ | Device UDID |
| serial_numbers | array[string] | _Optional_ | Serial Numbers |
| models | array[string] | _Optional_ | Model Identifiers |
| osversions | array[string] | _Optional_ | OS Version |
| tags | array[string] | _Optional_ | Tags |
| enrolldate_start | timestamp | _Optional_ | Enroll date start<br>_enrolldate_end needed_ |
| enrolldate_end | timestamp | _Optional_ | Enroll date end<br>_enrolldate_start needed_ |
| updatedate_start | timestamp | _Optional_ | Update date start<br>_updatedate_end needed_ |
| updatedate_end | timestamp | _Optional_ | Update date end<br>_updatedate_start needed_ |
| supervised | bool (true, false) | _Optional_ | Only supervised devices |
| only_deviceudid | bool (true, false) | _Optional_ | Return only devices UDID |
| specific_columns | array[string] | _Optional_ | Use this to retrieve specific attributes for each device. If this option is excluded, all device attributes will be returned.<br>Return only specific values:<br>'deviceudid', 'total_disk', 'os', 'serial_number', 'device_name', 'device_model', 'device_model_name', 'battery', 'osversion', 'date_info', 'carrier', 'roaming_enabled', 'isroaming','available_disk', 'wifi_mac_address', 'last_ip_beat', 'last_lan_ip', 'bluetooth_mac_address', 'is_supervised', 'date_app_info','date_last_beat', 'date_last_push', 'status', 'isActivationLockEnabled', 'isDeviceLocatorServiceEnabled','isDoNotDisturbInEffect', 'isCloudBackupEnabled', 'IsNetworkTethered', 'needosupdate', 'productkeyupdate','device_type', 'lostmode_status', 'is_muted', 'date_muted', 'activation_bypass', 'date_media_info','tags', 'iTunesStoreAccountHash', 'iTunesStoreAccountIsActive', 'date_profiles_info','ethernet_mac_address', 'model_name', 'LastCloudBackupDate', 'SystemIntegrityProtectionEnabled','BuildVersion', 'LocalHostName', 'HostName', 'OSUpdateSettings', 'ActiveManagedUsers','CurrentConsoleManagedUser', 'date_printers', 'AutoSetupAdminAccounts', 'appleTVid', 'asset_tag','ManagementStatus', 'OSUpdateStatus', 'AvailableOSUpdates', 'userid', 'useremail', 'username', 'usertype', 'date_kinfo', 'isDeviceLocatorServiceEnabled', 'has_password', 'TimeZone', 'cpu_model', 'installed_memory', 'hasvpn', 'vpn_status', 'latitude' and 'longitude' and 'altitude' (only available for devices in lost mode), 'DeviceAttestationStatus', 'CustomDeviceAttributes', 'last_ssid', 'ShipMode'<br>If no specific columns are requested, all Service Subscription data for cellular devices will be returned in the response for both Slot 1 and Slot 2. If you prefer to only receive specific data for Slot 1 and/or Slot 2, specify the keys below:<br>Slot 1: 'imeiOne', 'meidOne', 'CarrierSettingsVersionOne', 'CurrentCarrierNetworkOne', 'CurrentMCCOne', 'CurrentMNCOne', 'ICCIDOne', 'IsDataPreferredOne', 'IsRoamingOne', 'IsVoicePreferredOne', 'LabelOne', 'LabelIDOne', 'PhoneNumberOne', 'EIDOne'<br>Slot 2: 'imeiTwo', 'meidTwo', 'CarrierSettingsVersionTwo', 'CurrentCarrierNetworkTwo', 'CurrentMCCTwo', 'CurrentMNCTwo', 'ICCIDTwo', 'IsDataPreferredTwo', 'IsRoamingTwo', 'IsVoicePreferredTwo', 'LabelTwo', 'LabelIDTwo', 'PhoneNumberTwo', 'EIDTwo' |
| page | integer | _Optional_ | _Default 1<br>_ |
| page_size | integer | _Optional_ | _Default 50_ |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "list",
        "options": {
        "os": "ios",
        "supervised": "true",
        "page": 1,
        "specific_columns": [
            "device_name",
            "device_type",
            "serial_number",
            "os"
            ]
    }
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      devices: [
        {
          "idusermosyle": null,
          "idsharedgroup": null,
          "deviceudid": "00001234-000123400000A01B",
          "enrollment_type": "GENERAL",
          "status_login": "LOGGED",
          "date_lastlogin": "1684956727",
          "idaccount": null,
          "os": "ios",
          "total_disk": "64.0000000000",
          "serial_number": "A12B345K3P",
          "percent_disk": "0.81992155313492",
          "AutoSetupAdminAccounts": null,
          "date_info": "1694210840",
          "date_kinfo": "1694210840",
          "date_checkin": "1694210832",
          "date_enroll": "1694210832",
          "date_checkout": null,
          "device_name": "16.3.1-Mosyle",
          "device_model": "iPad12,1",
          "battery": "0.81",
          "osversion": "16.3.1",
          "carrier": null,
          "roaming_enabled": "0",
          "isroaming": "0",
          "imei": null,
          "meid": null,
          "available_disk": "52.4749794006",
          "wifi_mac_address": "60:99:AB:1A:A6:C9",
          "bluetooth_mac_address": "60:99:CD:1D:A8:90",
          "is_supervised": "1",
          "date_app_info": "1694210844",
          "date_last_beat": "1694210851",
          "date_last_push": null,
          "status": "IN",
          "isActivationLockEnabled": "0",
          "isDeviceLocatorServiceEnabled": "0",
          "isDoNotDisturbInEffect": "0",
          "isCloudBackupEnabled": "0",
          "IsNetworkTethered": "1",
          "needosupdate": "16.6.1",
          "productkeyupdate": "iOSUpdate20G81",
          "device_type": "TABLET",
          "lostmode_status": "DISABLED",
          "is_muted": "0",
          "date_muted": null,
          "activation_bypass": "1AB2C-DEF34-4XYZ-CTV3-ABCD-3XY2",
          "date_media_info": "1694210845",
          "tags": null,
          "is_deleted": "0",
          "iTunesStoreAccountHash": null,
          "iTunesStoreAccountIsActive": "0",
          "date_profiles_info": "1694210846",
          "ethernet_mac_address": null,
          "model_name": "iPad",
          "LastCloudBackupDate": null,
          "SystemIntegrityProtectionEnabled": null,
          "BuildVersion": "20D67",
          "LocalHostName": null,
          "HostName": null,
          "OSUpdateSettings": null,
          "ActiveManagedUsers": null,
          "CurrentConsoleManagedUser": null,
          "date_printers": null,
          "appleTVid": null,
          "asset_tag": null,
          "ManagementStatus": "{\"IsUserEnrollment\":false}",
          "OSUpdateStatus": "[{\"DownloadPercentComplete\":0,\"IsDownloaded\":false,\"ProductKey\":\"iOSUpdate\",\"Status\":\"Idle\"}]",
          "AvailableOSUpdates": "[{\"AllowsInstallLater\":false,\"Build\":\"20G81\",\"DownloadSize\":1710141753,\"HumanReadableName\":\"iPadOS 16.6.1\",\"InstallSize\":1202716672,\"IsCritical\":false,\"IsSecurityResponse\":false,\"ProductKey\":\"iOSUpdate20G81\",\"ProductName\":\"iOS\",\"RestartRequired\":true,\"SupplementalBuildVersion\":\"20G81\",\"Version\":\"16.6.1\"}]",
          "has_password": null,
          "TimeZone": "US\/Pacific",
          "activation_bypass_mdm": null,
          "open_direct_device_link": "https:\/\/mybusiness.mosyle.com\/#device_00001234-000123400000A01B",
          "device_model_name": "iPad (9th generation) (Wifi)"
        }
        }
      ],
      rows: 1,
      page_size: 50,
      page: 1
    }
  ]
}
```

Without 'os' key:

```json
{
  status: "OK",
  response: [
    {
      status: "MISSING_DATA",
      info: "Missing key: os"
    }
  ]
}
```

No devices found:

```json
{
  status: "OK",
  response: [
    {
      status: "DEVICES_NOTFOUND",
      info: "No devices found"
    }
  ]
}
```

Unknown columns passed on specific_columns key:

```json
{
  status: "OK",
  response: [
    {
      unknown_columns: [],
      status: "UNKNOWN_COLUMNS",
      info: "Unknown columns"
    }
  ]
}
```
