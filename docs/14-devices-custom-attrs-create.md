# Devices Operations - Create Custom Device Attributes

To create Custom Device Attributes you will access the Mosyle API endpoint **/devices** and pass the value **create_custom_device_attributes** through the parameter **operation**.

| Key | Type |  | Description |
|---|---|---|---|
| operation | String | _Required<br>_ | create_custom_device_attributes |
| os | String | _Required<br>_ | OS of the devices with the Custom Device Attribute [ios, tvos, mac, visionos] |
| unique_id | String | _Required_ | Unique ID of the Custom Device Attribute |
| name | String | _Required_ | Name of the Custom Device Attribute |
| value | String | _Required_ | Designated Value of the Custom Device Attribute |
| devices | String [array] | _Required_ | List of device UDIDs to be assigned the Custom Device Attribute |

**Example Request:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "create_custom_device_attributes",
     "os": "mac",
     "unique_id": "custom_cda",
     "name": "Custom Device Attribute",
     "value": "1234Value",
     "devices" :[
            "A000DA0A-F0EF-000C-0C0B-0BA000C00000"
        ]
}'
```

**Example Response:**

{
"status": "OK",
"response": [
{
"status": "OK",
"info": "Custom Device Attribute saved successfully"
}
]
}
