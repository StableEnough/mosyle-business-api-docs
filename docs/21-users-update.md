# Users Operations - Update Users

When you access the Mosyle API endpoint /**users** and pass the value **update_user** through the parameter **operation** you can update users in your company account. This action requires the key parameter **iduser** to indicate which user should be updated.

Pass the fields to be updated as a key. The list of parameters are in the table below.

| Key | Type | Required | Description |
|---|---|---|---|
| iduser | array[string] | _Required_ | Can be found in the response of the operation list_user |
| name | string | _Optional_ | User name |
| identifier | string | _Optional_ | User Identifier |
| email | string | _Optional_ |  |
| managedappleid | string | _Optional_ |  |
| type | enum ('ADMIN', 'GROUP_ADMIN', 'ENDUSER') | _Optional_ |  |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/users' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "update_user",
    "iduser": "100001",
     "name": "Admin New Name"
}'
```

Response:

```json
{
  status: "OK",
  response: [
    {
      status: "USER_UPDATED"
      info: "User updated. IDUSER: 100001",
    }
  ]
}
```

Fail if you don't send the 'iduser' parameter:

```json
{
  status: "OK",
  response: [
    {
      status: "MISSING_DATA",
      info: "Missing key: iduser."
    }
  ]
}
```

Or if you send an invalid iduser:

```json
{
  status: "OK",
  response: [
    {
      status: "IDUSER_INVALID",
      info: "Invalid data type for: iduser"
    }
  ]
}
```
