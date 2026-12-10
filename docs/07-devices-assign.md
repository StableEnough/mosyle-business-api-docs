# Devices Operations - Assign Devices

To assign devices to specific users you will access the Mosyle API endpoint **/devices** andpass the value **assign_device_user** through the parameter operation. This action requires the **assign** key parameter with the value as an array to include the _serial numbers_ and _user ID_ of the user to be assigned to the device.

| Key | Type | Required | Description |
|---|---|---|---|
| operation | string | _Required_ | assign_device_user |
| assign | array[string] | _Required_ | Serial Number and User ID |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "assign_device_user",
     "assign": [
          {"serialnumber": "ABC02DNZQ6L4", "iduser": "33334"}
            ]
}'
```

Example Response:

```json
{

  status: "OK",
  response: [
    {
      "status": "DEVICE_ASSIGNED",
      "device": {
        "deviceudid": "00012345-D02C-1AA0-A99E-97153XK97952",
        "os": "mac",
        "oldidusermosyle": null
      },
      "iduser": "33334",
      "serialnumber": "ABC02DNZQ6L4",
      "info": "Device (ABC02DNZQ6L4) assigned successful."
    }
  ]
}
```

Without “assign” key:

```json
{
  status: "OK",
  response: [
  {
   status: "MISSING_DATA",
   info: "Missing key: assign"
  }
  ]
}
```

Without “serialnumber” key:

```json
{
  status: "OK",
  response: [
  {
   status: "MISSING_DATA",
   array_key: “0”,
   info: "Missing key: serialnumber"
  }
  ]
}
```

Without “iduser” key:

```json
{
  status: "OK",
  response: [
  {
   status: "MISSING_DATA",
   array_key: “0”,
   info: "Missing key: iduser"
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
   status: "MISSING_DATA",
   info: "Missing key: operation"
  }
  ]
}
```

Without any device on “assign” field:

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
