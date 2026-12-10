# Devices Operations - List Custom Device Attributes

To list the Custom Device Attributes you will access the Mosyle API endpoint **/devices** and pass the value **list_custom_device_attributes** through the parameter **operation**.

| Key | Type |  | Description |
|---|---|---|---|
| operation | String | _Required_ | list_custom_device_attributes |
| os | String | _Required_ | OS of the devices with the Custom Device Attribute [ios, tvos, mac, visionos] |
| name | String | _Optional_ | Name of the Custom Device Attribute to search and list |

**Example request:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "list_custom_device_attributes",
     "os": "mac"
}'
```

**Example response:**

```json
{
  "status": "OK",
  "response": [
    {
      "status": "OK",
      "info": [
        {
          "Name": "Custom Device Attribute",
          "UniqueID": "custom_cda",
          "Value": "1234value",
          "LastUpdate": "1710266724",
          "Source": "API",
          "OS": "mac",
          "IsDeleted": "0"
        }
      ]
    }
  ]
}
```
