# Devices Operations - Delete Custom Device Attributes

To delete a Custom Device Attribute you will access the Mosyle API endpoint **/devices** and pass the value **delete_custom_device_attribute** through the parameter **operation**.

| Key | Type |  | Description |
|---|---|---|---|
| operation | String | _Required<br>_ | delete_custom_device_attribute |
| os | String | _Required<br>_ | OS of the devices with the Custom Device Attribute [ios, tvos, mac, visionos] |
| unique_id | String | _Required_ | Unique ID of the Custom Device Attribute |

**Example Request:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "delete_custom_device_attribute",
     "os": "mac",
     "unique_id": "new_custom_cda"
}'
```

**Example Response:**

```json
{
  "status": "OK",
  "response": {
  {
      "status": "OK",
      "info": "Custom Device Attribute deleted successfully"
    }
  }
}
```
