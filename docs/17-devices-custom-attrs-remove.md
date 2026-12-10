# Devices Operations - Remove Custom Device Attributes

To remove the assignment of Custom Device Attributes from devices you will access the Mosyle API endpoint **/devices** and pass the value **remove_custom_device_attributes** through the parameter **operation**.

| Key | Type |  | Description |
|---|---|---|---|
| operation | String | _Required<br>_ | remove_custom_device_attributes |
| os | String | _Required<br>_ | OS of the devices with the Custom Device Attribute [ios, tvos, mac, visionos] |
| unique_id | String | _Required_ | Unique ID of the Custom Device Attribute |
| devices | String [array] | _Required_ | List of device UDIDs to be removed/unassigned from the Custom Device Attribute |

**Example Request:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "remove_custom_device_attributes",
     "os": "mac",
     "unique_id": "new_custom_cda",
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
      "info": "Custom Device Attribute removed successfully"
    }
  }
}
```
