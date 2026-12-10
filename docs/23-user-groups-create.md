# User Groups Operations - Create User Groups

When you access the Mosyle API endpoint **/usergroups** passing the value **create_usergroup** through the parameter **operation** you will create a User Group in your company account.

This action requires the parameter keys – name, identifier, admins and endusers.

| Key | Type | Required | Description |
|---|---|---|---|
| name | string | _Required_ |  |
| identifier | string | _Required_ |  |
| id_parent | integer | _Optional_ | ID parent User Group |
| admins | array[integer] | _Optional_ | List with the IDs of the admins or group admins<br>that will be inserted in this group |
| endusers | array[integer] | _Optional_ | List with the IDs of the end users<br>that will be inserted in this group |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/usergroups' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "create_usergroup",
    "name": "Finance Department",
     "identifier": "finance01",
     "admins": [
            "1000",
            "1001"
            ],
     "endusers": [
            "1002",
            "1003"
            ]
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      users_registered: ["1000", "1002", "1003"],
      users_notfound: ["1001"],
      status: "USERGROUP_CREATED",
      info: "User Group created. IDUSERGROUP: 999"
    }
  ]
}
```

Without 'name' key:

```json
{
  status: "OK",
  response: [
    {
      status: "MISSING_DATA",
      info: "Missing key: name."
    }
  ]
}
```

If included 'idusergroup'. Required only in update_usergroup operation:

```json
{
  status: "OK",
  response: [
    {
      status: "WRONG_DATA",
      info: "The parameter idusergroup not required to create the User Group."
    }
  ]
}
```

A User Group with this 'identifier' already exists:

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
