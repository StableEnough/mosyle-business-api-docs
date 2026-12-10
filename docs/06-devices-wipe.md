# Devices Operations - Wipe Devices

To wipe a device you will access the Mosyle API endpoint **/devices** and pass the value **wipe_devices** through the parameter **operation**. This action requires the _device UDID_ is sent through the key parameter **devices** and/or the _device groups ID_ sent through the key parameter **groups**. You can also send both on the same request.

| Key | Type |  | Description |
|---|---|---|---|
| operation | String | _ Required_ | wipe_devices |
| devices | Array | _ Required*_ | An array of Unique Device Identifier (UDID). |
| groups | Array | _Optional_ | An array of Device Group IDs - Sends the command to all devices in the group |
| options | Object (key => value) | _ Optional_ | pin_code (6 digits) [macOS only]<br>PreserveDataPlan (bool) [iOS only]<br>DisallowProximitySetup (bool) [iOS only]<br>RevokeVPPLicenses (bool) [iOS & tvOS only]<br>EnableReturnToService (bool) [iOS & tvOS only] - When enabled, this service will use the default WiFi which can be set in the WiFi Authentication profile.<br>ShouldRetryEnrollment (bool) [iOS/iPadOS27+ only] - When enabled, the device retries Return to Service enrollment if the initial enrollment fails after erasure. Requires "EnableReturnToService" to be true. |

* * If a **Device Group ID** has been passed, it is not required to include the **Unique Device Identifier**.

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "wipe_devices",
    "devices": [
        "b291cdfoic3cb7c9cc106beac1b54279a642agr5",
        "cb6oic2853bdf6a4ldd98f7d2c5cef824547b4de"
            ]
}'
```

Example response:

```json
{
  status: "OK",
  response: [
    {
      status: "COMMAND_SENT",
      info: "Command sent successfully."
    }
  ]
}
```

Without 'devices' key:

```json
{
  status: "OK",
  response: [
    {
      status: "MISSING_DATA",
      info: "Missing key: devices"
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
      devices_notfound: [],
      status: "DEVICES_NOTFOUND",
      info: "No devices found"
    }
  ]
}
```

Some devices not found:

```json
{
  status: "OK",
  response: [
    {
      devices_notfound: [],
      status: "COMMAND_SENDED",
      info: "Command sent successfully."
    }
  ]
}
```
