# User Groups Operations - List User Groups

When you access the Mosyle API endpoint **/usergroups** passing the value **list_usergroup** through the parameter **operation** you will list all user groups.

You can send the parameter options as an array to filter your search, see the following table with some more options.

| Key | Type | Required | Description |
|---|---|---|---|
| idusergroups | array[integer] | _Optional_ |  |
| idusergroups_parent | array[integer] | _Optional_ | Get the children of the inputted user group |
| identifiers | array[string] | _Optional_ |  |
| name_like | string | _Optional_ |  |
| return_only_ids | bool (true, false) | _Optional_ | Return only User Groups IDs |
| return_count | bool (true, false) | _Optional_ | Return the number of results found |
| page | integer | _Optional_ | _Default 1<br>50 results per page_ |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/usergroups' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "operation": "list_usergroup",
        "options": {
        "idusergroups": [
            "1000",
            "1001"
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
      usergroups: [
        {
          idusergroup: "1000",
          identifier: "usergroup_1000",
          name: "Sales",
          idusergroup_parent: "999",
          date_created: "1541611434",
          date_modified: "1542133987",
          is_removed: false,
          idusers_primary: [ ]
        }, {
          idusergroup: "1001",
          identifier: "usergroup_1001",
          name: "Statistics",
          idusergroup_parent: "999",
          date_created: "0",
          date_modified: "1542190104",
          is_removed: false,
          idusers_primary: [10001, 10002]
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
      usergroups: [1000, 1001],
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
      usergroups: 2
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
      status: "USERGROUP_NOTFOUND"
      info: "User groups not found."
    }
  ]
}
```
