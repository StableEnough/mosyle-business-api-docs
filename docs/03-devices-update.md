# Devices Operations - Update Devices

To update a device, you will access the Mosyle API endpoint **/devices** and pass the value **update_device** through the parameter **operation,** this action requires the key parameter _serialnumber_ to filter which devices you want to update.

You can pass what fields you want to update as a key, see the options below:

| Key | Type | Required | Description |
|---|---|---|---|
| serialnumber or deviceudid | string | _Required_ | Serial number or the Device UDID |
| asset_tag | array[string] | _Optional_ | Asset tag |
| tags | array[string] | _Optional_ | Tags |
| device_name | string | _Optional_ | Device name |
| notes | string | _Optional_ | Notes |
| lockmessage | string | _Optional_ | Lock message: message that you want<br>to show when device is locked |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "update_device",
    "serialnumber": "JAYT56EFSR23",
"asset_tag": [
            "Sales-SR23"
            ],
     "tags": [
            "Sales",
            "Statistics"
            ],
     "device_name": "iPad Sales",
     "notes": "Notes about the device",
     "lockmessage": "Lock Message Here"
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      status: "DEVICE_UPDATED",
      info: "Device updated. SERIALNUMBER: JAYT56EFSR23"
    }
  ]}
```

Without 'serialnumber' key:

```json
{
  status: "OK",
  response: [
    {
      status: "MISSING_DATA",
      info: "Missing key: serialnumber"
    }
  ]
}
```

Without any field:

```json
{
  status: "OK",
  response: [
    {
      status: "NO_DEVICE_UPDATED",
      info: "Any device updated"
    }
  ]
}
```

`
`
