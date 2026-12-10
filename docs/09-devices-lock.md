# Devices Operations - Lock Devices

To lock a device you will access the Mosyle API endpoint **/devices** and pass the value **lock_device** through the parameter **operation**. This action requires the device UDIDis sent through the key parameter devices and a six-digit PIN through the key parameter **pincode**. Optionally you can send a message to be displayed on the lock screen of the device through the key parameter **lockmessage.**

| Key | Type | Required | Description |
|---|---|---|---|
| devices | Array[string] | _Required*_ | Device(s) UDID |
| pincode | Integer | _Optional_ | Six-character PIN code (macOS only) |
| phonenumber | String | _Optional_ | The phone number to display on the Lock Screen of the device |
| lockmessage | String | _Optional_ | The message to display on the Lock Screen of the device |

* The **pincode** key value is available in **macOS 10.8 and later**. If no new PIN code is provided, the last configured PIN code will be used. It's important to note that this setting has no effect on iOS devices.

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "lock_device",
    "devices": [
        "b291cdfoic3cb7c9cc106beac1b54279a642agr5",
        "cb6oic2853bdf6a4ldd98f7d2c5cef824547b4de"
            ],
     "pincode": "123456",
     "lockmessage": "Some message"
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

If a device is not found, the devices_notfound node will bring its udid:

```json
{
  status: "OK",
  response: [
    {
      devices_notfound: ['UDID2'],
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

The 'devices' key is empty:

```json
{
  status: "OK",
  response: [
    {
      status: "INVALID_DATA",
      info: "The device key is empty. Please, check and try again"

    }
  ]
}
```

The 'pincode' key is not an six-character integer:

```json
{
  status: "OK",
  response: [
    {
      status: "INVALID_DATA",
      info: "The pincode key must be a six-character integer"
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
      devices_notfound: ['UDID1', 'UDID2'],
      status: "ERROR",
      info: "The device selected is not valid. Please, check the device and try again"
    }
  ]
}
```
