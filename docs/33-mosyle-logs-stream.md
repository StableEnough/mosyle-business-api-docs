# Mosyle Logs Stream - Mosyle Logs Stream

To use the Mosyle Logs Stream API, you first need to configure the options under Organization > Integrations > Mosyle Logs Stream. When configuring the integration method, choose “Mosyle Logs Stream API”.

**Obtain Access Token**
Once Mosyle Logs Stream API is configured, you will see your access token and the option to configure the Access Method as well as select the Log Streams of interest.

You’ll make requests to the endpoint "https://businessapilogs.mosyle.com/v1". The Mosyle API supports the POST request method. All API responses are structured in JSON format.

**Request Bearer Token**
To start, make a request to the Mosyle API endpoint "**/login** " including the email and password in the body of the request and the access token in the header.

Example request:

```bash
curl --include --location 'https://businessapilogs.mosyle.com/v1/login' \
--header 'accessToken: Access_Token' \
--header 'Content-Type: application/json' \
--data-raw '{
    "email" : "User_Email",
    "password" : "User_Password"
}'
```

Example response:

```http
HTTP/1.1 200 OK
Date: Mon, 21 Aug 2023 17:31:09 GMT
Server: Apache
X-Frame-Options: SAMEORIGIN
X-XSS-Protection: 1; mode=block
X-Content-Type-Options: nosniff
Content-Security-Policy: frame-src 'self' 'unsafe-eval' 'unsafe-inline' *.mosyle.com frame-ancestors 'self' *.mosyle.com ;default-src 'self' 'unsafe-inline' 'unsafe-eval' *.googleapis.com  *.mosyle.com *.windows.net *.stripe.com *.apple-mapkit.com *.apple.com
Strict-Transport-Security: max-age=63072000; includeSubdomains;
Set-Cookie: PHPSESSID=8901c23c1234e5678b901d2a34a56cc7; path=/; domain=.mosyle.com; secure; HttpOnly
Expires: Thu, 19 Nov 1981 08:52:00 GMT
Cache-Control: no-store, no-cache, must-revalidate
Pragma: no-cache
Authorization: Bearer Bearer_Token
Content-Length: 59
Content-Type: application/json

{"UserID":"User_ID","email":"User_Email"}
```

The response will contain a Bearer Token as a JSON Web Token (JWT) in the header which will be needed for subsequent requests. The token will expire every 24 hours and will need to be renewed.

When accessing any other Mosyle Logs Stream API endpoints, include the string "Bearer" followed by the JWT in the request header along with the access token.

**Note:** If you are using PowerShell, you will need to utilize 'Invoke-WebRequest' to view the Bearer token to then parse or copy/paste it as necessary.

The following snippet will be used in all subsequent requests:

```bash
curl --location 'https://businessapilogs.mosyle.com/v1' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
```

**Request Logs Stream**

When you access the Mosyle Logs Stream API endpoint **/logsstream**, all selected logs will be listed.

You can pass an additional parameter to filter your search or change the result.

Available options:

| Key | Type | Required | Description |
|---|---|---|---|
| LogType | String [array] | _Required_ | Array containing the types of logs you want to retrieve (among those selected previously in Mosyle Logs Stream Form). Available options: zero_trust, action_logs, compliance, av, and dns. |
| page | Integer | _Optional_ | _Default 1<br>50 results per page_ |

**Example request:**

```bash
curl --location 'https://businessapilogs.mosyle.com/v1/logsstream' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "LogType": [
            "zero_trust",
            "action_logs",
            "compliance",
            "av",
            "dns"
            ]
}'
```

**Example Response:**

```json
{
  "status": "OK",
  "response": {
    "av": {
      "Logs": [

      ],
      "Page": 1,
      "ItensPerPage": 5000,
      "TotalLogs": 0,
      "TotalPages": 1
    },
    "zero_trust": {
      "Events": {
        "TotalLogs": 1,
        "TotalPages": 1,
        "Page": 1,
        "ItensPerPage": 2500,
        "Logs": [
          {
            "Device": "MacBook Air",
            "Application": "com.google.Chrome.UpdaterPrivilegedHelper",
            "FileName": "com.google.Chrome.UpdaterPrivilegedHelper",
            "Action": "Trusted",
            "Source": "Manual",
            "Timestamp": "1710264696",
            "Identifier": "com.google.Chrome.UpdaterPrivilegedHelper",
            "Hash": "4e28088b...",
            "SigningID": "com.google.Chrome.UpdaterPrivilegedHelper",
            "Path": "/Applications/Google Chrome.app/Contents/Library/LaunchServices/com.google.Chrome.UpdaterPrivilegedHelper",
            "FileType": "Binary"
          }
        ]
      }
    },
    "dns": [

    ],
    "compliance": {
      "macOS": {
        "Page": 1,
        "ItensPerPage": 2500,
        "TotalLogs": 0,
        "TotalPages": 0,
        "Logs": [

        ]
      },
      "iOS": {
        "Page": 1,
        "ItensPerPage": 2500,
        "TotalLogs": 1,
        "TotalPages": 1,
        "Logs": [
          {
            "Status": "Lost Compliance",
            "RuleName": "Cookies are allowed from visited websites only",
            "Timestamp": "01:00 PM - 03/12/2024",
            "DeviceName": "iPad 100",
            "SerialNumber": "123456CD78",
            "E-mail": "test@mail.com"
          }
        ]
      }
    },
    "action_logs": {
      "Page": 1,
      "ItensPerPage": 5000,
      "TotalLogs": 2,
      "TotalPages": 1,
      "Logs": [
        {
          "UserName": "Jane Smith",
          "Action": "Save Device Group",
          "ActionDate": "1710267184",
          "Content": "Name: ##DEVICE GROUP VS\n",
          "IP": "::1",
          "E-mail": "jane.smith@mail.com"
        },
        {
          "UserName": "John Doe",
          "Action": "Save Mosyle Logs Stream Profile",
          "ActionDate": "1710267152",
          "Content": "Profile Name: #1 - John Doe\nProfile Type: Mosyle Logs Stream\n",
          "IP": "192.168.65.1",
          "E-mail": "john.doe@mosyle.com"
        }
      ]
    }
  }
}
```
