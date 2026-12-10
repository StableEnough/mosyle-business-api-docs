# Devices Operations - Shutdown Devices

To shutdown a device you will access the Mosyle API endpoint **/devices** and pass the value **shutdown_devices** through the parameter **operation**. This action requires the _device UDID_ is sent through the key parameter **devices** and/or the _device groups ID_ sent through the key parameter **groups**. You can also send both on the same request.

| Key | Type | Required | Description |
|---|---|---|---|
| devices | array[string] | _Required*_ | Devices UDID |
| groups | array[string] | _Optional_ | Device Group ID - Sends the command to all devices in the group |

* * If a **Device Group ID** has been passed, it is not required to include the **Unique Device Identifier**.

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "shutdown_devices",
    "devices": [
        "b291cdfoic3cb7c9cc106beac1b54279a642agr5",
        "cb6oic2853bdf6a4ldd98f7d2c5cef824547b4de"
            ]
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      status: "COMMAND_SENDED",
      info: "Command sent successfully"
    }
  ]}
```

Without ‘devices’ key:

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

`
`
