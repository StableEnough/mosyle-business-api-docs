# Device Groups Operations - List Device Groups

When you access the Mosyle API endpoint **/devicegroups** passing the value **list_devicegroup** through the parameter **operation** you will list all device groups. To list all devices of a specific device group, pass the value **list_devicegroup_devices** through the parameter **operation**.

Available options:

| Key | Type | Required | Description |
|---|---|---|---|
| os | enum ('ios', 'mac', 'tvos', 'visionos') | _Required_ | Operating System |
| page | integer | _Optional_ | Default 1<br>50 results per page |
| is_security_group | integer (0 or 1) | _Optional_ | Default 0<br>0: list only non-security device groups<br>1: list all device groups, including security groups |
| security_compliance_status | enum ('noncompliant' or 'compliant') | _Optional_ | Default: none 'noncompliant': lists only UDIDs of devices that are not compliant with the security (Hardening & Compliance) device group<br>'compliant': lists only UDIDs of devices that are compliant with the security (Hardening & Compliance) device group |
| page_size | integer | _Optional_ | Results per page. Default 50 |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/devicegroups' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "list_devicegroup",
    "options": {
        "os": "ios"
    }
}'
```

Example Response:

```json
{
  status: 'OK',
  response: [
    {
      devicegroups: [
        {
          id: '13',
          name: 'My Device Group',
          device_numbers: '0',
        }
      ],
      rows_count: 1
      page_size: 50
      page: 1
    }
  ]
}
```

Without 'os' key:

```json
{
  status: 'OK',
  response: [
    {
      status: 'MISSING_DATA',
      info: 'Missing key: os'
    }
  ]
}
```
