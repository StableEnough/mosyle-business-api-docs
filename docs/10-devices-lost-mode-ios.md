# Devices Operations - Lost Mode (iOS only)

To manage Lost Mode you will access the Mosyle API endpoint **/lostmode** and pass the value **enable** , **disable** , **play_sound** , or **request_location** through the parameter **operation**. This action requires the device UDID is sent through the key parameter devices and/or the device groups ID sent through the key parameter **groups**. A message to be displayed on the screen is also required to be sent through the key parameter **message**.

| Key | Type |  | Description |
|---|---|---|---|
| operation | string | _ Required_ | enable<br>disable<br>play_sound<br>request_location |
| devices | array[string] | _ Required*_ | Array of Unique Device Identifier (Device UDID) |
| groups | array[string] | _ Optional_ | Array of Device Group ID |
| message | string | _ Required_ | Message to be shown on the screen |
| phone_number | string | _ Optional_ | The phone number will be shown on the screen along with the message. |

* * If a **Device Group ID** has been passed, it is not required to include the **Unique Device Identifier**.

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/lostmode' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "enable",
    "devices": [
        "b291cdfoic3cb7c9cc106beac1b54279a642agr5",
        "cb6oic2853bdf6a4ldd98f7d2c5cef824547b4de"
            ],
     “message”: “Some message”
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      status: "COMMAND_SENDED",
      info: "Command sent successfully"
    }
  ]
}
```
