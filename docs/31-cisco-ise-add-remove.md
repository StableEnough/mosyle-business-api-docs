# Cisco ISE - Add and Remove Devices (Cisco ISE)

To add or remove a device from the Cisco ISE list you will access the Mosyle API endpoint **/ciscoise** and pass the value **add** or **remove** through the parameter **action**.

| Key | Type |  | Description |
|---|---|---|---|
| action | String | _Required_ | add<br>remove |
| wifimac | String | _Required_ | WiFi MAC Address of the device |
| serialnumber | String | _Required_ | Serial Number of the device |
| model | String | _Optional_ | Device model (limit 50 characters) |

**Example request:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/ciscoise' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "action": "add",
     "wifimac": "12:34:AB:5C:D6:7E",
     "serialnumber": "A1B2CDEF3G"
}'
```
