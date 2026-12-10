# User Groups Operations - Remove Users

When you access the Mosyle API endpoint **/usergroups** passing the value remove_users through the parameter **operation** you can remove users from a User Group in your company account.

This action requires the key parameter idusergroup to filter which User Group you want to remove the users.

| Key | Type | Required | Description |
|---|---|---|---|
| idusergroup | integer | _Required_ | User Group ID |
| admins | array[integer] | _Optional_ | The Mosyle User ID for all admins or group admins you want removed from the user group |
| endusers | array[integer] | _Optional_ | The Mosyle User ID for all end users you want removed from the user group |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/usergroups' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "remove_users",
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
      users_removed:["1002", "1004", "1005"],
      status: "USERS_REMOVED",
      info: "Users removed."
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
