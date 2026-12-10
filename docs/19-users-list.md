# Users Operations - List Users

When you access the Mosyle API endpoint **/users** and pass the value **list_users** through the parameter **operation** you will list all users in your company account.

You can send the parameter options as an array to filter your search, for example, options['types'] => 'ADMIN', to see only ADMIN users, see the following table with some more options.

| Key | Type | Required | Description |
|---|---|---|---|
| idusers | array[integer] | _Optional_ | Unique Internal Mosyle ID |
| types | array['ADMIN', 'GROUP_ADMIN', 'ENDUSER'] | _Optional_ | User type |
| identifiers | array[string] | _Optional_ | User Identifier |
| idusergroups | array[integer] | _Optional_ | All users in these user groups |
| names | array[string] | _Optional_ | Users with this exact match name |
| name_like | string | _Optional_ | Users with name or identifier like the inputted |
| emails | array[string] | _Optional_ |  |
| return_only_ids | bool (true, false) | _Optional_ | Return only User IDs |
| return_count | bool (true, false) | _Optional_ | Return the number of results found |
| group_by_types | bool (true, false) | _Optional_ | Return the count the of users found in the inputted type |
| page | integer | _Optional_ | _Default 1<br>_ |
| page_size | integer | _Optional_ | _Default 50_ |
| assigned_devices | bool (true, false) | _Optional_ | Return all devices assigned to the user |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/users' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "list_users",
        "options": {
        "types": [
            "ADMIN",
            "ENDUSER"
            ]
    }
}'
```

Example Response:

```json
{
  status: "OK",
  response: [
    {
      users: [
        {
          iduser: "100001",
          code: "CODE2",
          name: "End User 01",
          type: "ENDUSER",
          identifier: "end.user01",
          email: "end.user01@mosyle.com",
          is_removed: false
        }, {
          iduser: "100002",
          code: "CODE2",
          name: "End User 02",
          type: "ENDUSER",
          identifier: "end.user02",
          email: "end.user02@mosyle.com",
          is_removed: false
        }
      ],
      rows: 2,
      page: 1,
      page_size: 50
    }
  ]
}
```

If send 'return_only_ids' as true:

```json
{
  status: "OK",
  response: [
    {
      users: [100001, 100002],
      rows: 2,
      page: 1,
      page_size: 50
    }
  ]
}
```

If send 'return_count' as true:

```json
{
  status: "OK",
  response: [
    {
      users: 2
    }
  ]
}
```

If send 'group_by_types' as true:

```json
{
  status: "OK",
  response: [
    {
      types: {
        ADMIN: "0",
        GROUP_ADMIN: "0",
        ENDUSER: "2"
      }
    }
  ]
}
```

Fail:

```json
{
  status: "OK",
  response: [
    {
      status: "USERS_NOTFOUND",
      info: "No users found"
    }
  ]
}
```
