# Devices Operations - Update Custom Device Attributes

To update Custom Device Attributes you will access the Mosyle API endpoint **/devices** and pass the value **update_custom_device_attributes** through the parameter **operation**.

To update the value of a Custom Device Attribute, the **old_unique_id** and **unique_id** will remain the same. Just pass the updated **value** on the request.

| Key | Type |  | Description |
|---|---|---|---|
| operation | String | _Required<br>_ | update_custom_device_attributes |
| os | String | _Required<br>_ | OS of the devices with the Custom Device Attribute [ios, tvos, mac, visionos] |
| old_unique_id | String | _Required_ | Original Unique ID of the Custom Device Attribute that will be updated |
| unique_id | String | _Required_ | Unique ID of the updated Custom Device Attribute |
| name | String | _Required_ | Name of the Custom Device Attribute |
| value | String | _Required_ | Designated Value of the Custom Device Attribute |

**Example Request:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "update_custom_device_attributes",
     "os": "mac",
     "old_unique_id": "custom_cda",
     "unique_id": "new_custom_cda",
     "name": "Custom Device Attribute",
     "value": "1234_New_Value"
}'
```

**Example Response:**

```json
{
  "status": "OK",
  "response": {
  {
      "status": "OK",
      "info": "Custom Device Attribute saved successfully"
    }
  }
}
```
