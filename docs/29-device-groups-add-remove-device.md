# Device Groups Operations - Add / Remove Device

When you access the Mosyle API endpoint **/devicegroups** passing the value **update_devices** through the parameter **operation** you can add or remove specific device UDIDs from a device group. This action requires the key parameter **iddevicegroup** to filter which Device Group you want to add or remove the devices.

Available options:

| Key | Type | Required | Description |
|---|---|---|---|
| operation | string | _Required_ | update_devices |
| iddevicegroup | integer | _Required_ | Device Group ID |
| add | [string] | _Optional*_ | List of the Device UDIDs to add to the specific device group |
| remove | [string] | _Optional*_ | List of the Device UDIDs to remove from the specific device group |

*  At least one must be included

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devicegroups' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "update_devices",
    "iddevicegroup": "154",
    "add": ["AAAAAAAA-1234-4321-A1B2-AAAAAAAAAAAA"]
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      status: "OK",
      info: "110",
      devices_not_found: []
    }
  ]
}
```
