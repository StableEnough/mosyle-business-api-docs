# Users Operations - Create Users

When you access the Mosyle API endpoint **/users** and pass the value **create_user** through the parameter **operation** you will create users in your company account.

| Key | Type | Required | Description |
|---|---|---|---|
| user_id | string | _Required_ | User Unique Identifier |
| name | string | _Required_ | User name |
| type | enum ('ENDUSER') | _Required_ | User type (case-sensitive) |
| email | string | _Optional_ |  |
| welcome_email | numeric(0, 1) | _Optional_ | Send a email right after the user is created |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/users' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
     "operation": "create_user",
    "user_id": "user.test",
     "name": "User Test",
     "email": "user.test@mosyle.com",
     "welcome_email": "1"
}'
```

Example Response:

```json
{
  status: 'OK',
  response: [
    {
      status: 'USER_CREATED',
      info: 'User created. USERID: end.user.test'
    }
  ]
}
```

Fail if missing 'id_user' key:

```json
{
  status: 'OK',
  response: [
    {
      status: 'MISSING_DATA',
      info: 'Missing key: id_user.'
    }
  ]
}
```

Other fail possibility, user identifier already in use:

```json
{
  status: 'OK',
  response: [
    {
      status: 'USERID_EXISTS',
      info: 'User ID already exists. USERID: end.user.test'
    }
  ]
}
```

Or invalid data type:

```json
{
  status: 'OK',
  response: [
    {
      status: 'INVALID_DATA',
      info: 'Invalid type of data: user_id. USERID: '
    }
  ]
}
```

User successfully added with 'welcome email' but something went wrong sending the email:

```json
{
  status: 'OK',
  response: [
    {
      status: 'USER_CREATED',
      info: 'User created. USERID: end.user.test'
      welcome_email: 'Error: Message'
    }
  ]
}
```
