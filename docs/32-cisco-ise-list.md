# Cisco ISE - List Devices (Cisco ISE)

To list devices from the Cisco ISE list you will access the Mosyle API endpoint **/getciscoise** and pass the parameter **paging**.

| Key | Type |  | Description |
|---|---|---|---|
| paging | String | _Required_ | Starts at 0 |

**Example request:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/getciscoise' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "paging": "0"
}'
```
