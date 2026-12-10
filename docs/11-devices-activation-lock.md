# Devices Operations - Activation Lock

When you access the Mosyle API endpoint **/devices** passing the value **enable_activationlock** through the parameter **operation** you will enable MDM initiated Activation Lock on all listed devices.

To disable MDM initiated Activation Lock, access the Mosyle API endpoint **/devices** passing the value **disable_activationlock** through the parameter operation.

Available options:

| Key | Type | Required | Description |
|---|---|---|---|
| operation | String | _Required_ | enable_activationlock<br>disable_activationlock |
| devices | Array [string] | _Required___ | Array of Unique Device Identifier (Device UDID) |
| lost_message | String | _Optional_ | The message to display on the screen of the device |

**Example Request to Enable Activation Lock:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "enable_activationlock",
    "devices" : [
        "ABCDEF12-34567890ABCDEF12",
        "ABCDEF12-34567890ABCDEF34"
        ],
    "lost_message": "Enter your Lost Message"
}'
```

**Example Request to Disable Activation Lock:**

```bash
curl --location 'https://businessapi.mosyle.com/v1/devices' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "disable_activationlock",
    "devices" : [
        "ABCDEF12-34567890ABCDEF12",
        "ABCDEF12-34567890ABCDEF34"
        ]
}'
```
