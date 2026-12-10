# Devices Operations - Assign Custom Device Attributes

To assign Custom Device Attributes to devices you will access the Mosyle API endpoint **/devices** and pass the value **assign_custom_device_attributes** through the parameter **operation**.

| Key | Type |  | Description |
|---|---|---|---|
| operation | String | _Required<br>_ | assign_custom_device_attributes |
| os | String | _Required<br>_ | OS of the devices with the Custom Device Attribute [ios, tvos, mac, visionos] |
| unique_id | String | _Required_ | Unique ID of the Custom Device Attribute |
| value | String | _Required_ | Value of the Custom Device Attribute to be assigned |
| devices | String [array] | _Required_ | List of device UDIDs to be assigned the Custom Device Attribute |

**Example Request:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "assign_custom_device_attributes",
     "os": "mac",
     "unique_id": "custom_cda",
     "value": "Custom Attribute",
     "devices" :[
            "A000DA0A-F0EF-000C-0C0B-0BA000C00000"
        ]
}'
```

**Example Response:**

```json
{
  "status": "OK",
  "response": {
  {
      "status": "OK",
      "info": "Custom Device Attribute assigned successfully"
    }
  }
}
```
