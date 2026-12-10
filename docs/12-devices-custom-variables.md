# Devices Operations - Custom Variables

To create a Custom Variable you will access the Mosyle API endpoint **/variables** and pass the value **save** through the parameter **operation**. This action requires the key parameter **name** along with the **value** be sent.

To delete a Custom Variable you will access the Mosyle API endpoint **/variables** and pass the value **delete** through the parameter **operation**. This action requires the key parameter **name** be sent to indicate the variable to be deleted. The key parameter **value** is not required.

| Key | Type | Required | Description |
|---|---|---|---|
| operation | string | _Required_ | save, delete, or list |
| name | string | _Required for 'save' or 'delete' operations_ |  |
| value | string | _Required for 'save' operation_ | value of the custom variable |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/variables' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "save",
    "name": "COLOR",
     "value": "BLUE"
}'
```

Response:

```json
{
  status: "OK",
  response: [
    {
      status: "OK",
      name: "COLOR"
    }
  ]
}
```
