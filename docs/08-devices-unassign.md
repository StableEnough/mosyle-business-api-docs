# Devices Operations - Unassign Devices

To unassign devices from specific users you will access the Mosyle API endpoint **/devices** and pass the value **change_to_limbo** through the parameter **operation.** This action requires the **devices** key parameter with the value as an array to include the _device UDID_.

| Key | Type |  | Description |
|---|---|---|---|
| operation | String | _ Required_ | change_to_limbo |
| devices | Array | _ Required*_ | An array of Unique Device Identifier (UDID). |
| groups | Array | _Optional_ | An array of Device Group IDs - Sends the command to all devices in the group |

* * If a **Device Group ID** has been passed, it is not required to include the **Unique Device Identifier**.

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "change_to_limbo",
    "devices": [
        "b291cdfoic3cb7c9cc106beac1b54279a642agr5",
        "cb6oic2853bdf6a4ldd98f7d2c5cef824547b4de"
            ]
}'
```

Response:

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
      info: "No devices or groups found"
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
      status: "COMMAND_SENT",
      info: "Command sent successfully."
    }
  ]
}
```

`
`
