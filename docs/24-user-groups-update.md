# User Groups Operations - Update User Groups

When you access the Mosyle API endpoint **/usergroups** passing the value **update_usergroup** through the parameter **operation** you can Update a User Group in your company account.

This action requires the key parameter **idusergroup** to filter which User Group you want to update. Check the additional keys available in the table below.

| Key | Type | Required | Description |
|---|---|---|---|
| idusergroup | array[string] | _Required_ | The list with the ID of the User Groups that will be updated |
| name | string | _Optional_ |  |
| identifier | string | _Optional_ |  |
| id_parent | integer | _Optional_ | ID parent User Group |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/usergroups' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "update_usergroup",
    "idusergroup": "999",
     "name": "New Name User Group"
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      status: "USERGROUP_UPDATED",
      info: "User Group updated. IDUSERGROUP: 999"
    }
  ]
}
```

Without sending 'idusergroup' key:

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

The user group sent was not found:

```json
{
  status: "OK",
  response: [
    {
      status: "USERGROUP_NOTFOUND",
      info: "The user group not found. Parameter: idusergroup."
    }
  ]
}
```

Already exists a User Group with this 'identifier' sent:

```json
{
  status: "OK",
  response: [
    {
      status: "USERGROUP_EXISTS",
      info: "Already exists a User Group with this identifier. Parameter: identifier."
    }
  ]
}
```

The user group parent sent was not found:

```json
{
  status: "OK",
  response: [
    {
      status: "USERGROUPPARENT_NOTFOUND",
      info: "The user group parent not found. Parameter: idparent."
    }
  ]
}
```
