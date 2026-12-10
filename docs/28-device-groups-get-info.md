# Device Groups Operations - Get Info

When you access the Mosyle API endpoint **/devicegroups** passing the value **get_info** through the parameter **operation** you will list all device UDIDs from a specific device group.

Note: To retrieve the device group ID, use the endpoint /devicegroups passing the value list_devicegroup through the parameter operation.

Available options:

| Key | Type | Required | Description |
|---|---|---|---|
| operation | string | _Required_ | get_info |
| iddevicegroup | integer | _Required_ | Device Group ID - List all device UDIDs from a specific group |
| security_compliance_status | enum ('noncompliant' or 'compliant') | _Optional_ | Default: none 'noncompliant': lists only UDIDs of devices that are not compliant with the security (Hardening & Compliance) device group<br>'compliant': lists only UDIDs of devices that are compliant with the security (Hardening & Compliance) device group |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devicegroups' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "get_info",
    "options": {
        "iddevicegroup": "3510"
    }
}'
```

Example Response:

```json
{
  "status": "OK",
  "response": {
    "devicegroup": {
      "name": "My Device Group",
      "udids": [
        "AAAAAAAA-B1B2-C3C4-D1D2-BBBBBBBBBBBB",
        "BBBBBBBB-B1B2-C3C4-D1D2-AAAAAAAAAAAA"
      ]
    }
  }
}
```

Without 'iddevicegroup' key:

```json
{
  status: "OK",
  response: {
      status: "MISSING_DATA",
      info: "Missing key: iddevicegroup. Please, enter the device group ID."
    }
```
