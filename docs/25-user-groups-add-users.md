# User Groups Operations - Add Users

When you access the Mosyle API endpoint **/usergroups** passing the value insert_users through the parameter **operation** you can add users to a User Group in your company account.

This action requires the key parameter **idusergroup** to filter which User Group you want to add the users.

| Key | Type | Required | Description |
|---|---|---|---|
| idusergroup | integer | _Required_ | User Group ID |
| admins | array[integer] | _Optional_ | The Mosyle User ID for all admins or group admins you want add to the user group |
| endusers | array[integer] | _Optional_ | The Mosyle User ID for all end users you want add to the user group |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/usergroups' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "insert_users",
    "idusergroup": "999",
    "admins": ["1001"],
    "endusers": ["1002", "1004"]
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      users_notfound: ["1001", "1003"],
      users_registrered:["1002", "1004", "1005"],
      status: "USERS_ADDED",
      info: "Users added."
    }
  ]
}
```

Without 'idusergroup' key:

```json
{
  status: "OK",
  response: [
    {
      status: "MISSING_DATA",
      info: "Missing key: idusergroup."
    }
  ]
}
```

Without 'admins' or 'endusers' key:

```json
{
  status: "OK",
  response: [
    {
      status: "MISSING_DATA",
      info: "Missing key: admins/endusers."
    }
  ]
}
```
