# Action Logs - List

When you access the Mosyle API endpoint **/adminlogs** , all Administrative action logs will be listed.

You can pass additional parameters to filter your search or change the result.

Available options:

| Key | Type |  | Description |
|---|---|---|---|
| page | Integer | _ Optional_ | The API does not send the entire list of logs in one request. Pagination should be used to get more data if the response has more pages (default: 1). |
| filter_options | Array of strings | _ Optional_ | Values that can be used to filter the Action Logs: start_date (timestamp), end_date (timestamp), idusers (array of users id). |

Example request:

```bash
curl --location 'https://businessapi.mosyle.com/v1/adminlogs' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
--data '{
    "page": "1",
    "filter_options": {
        "start_date": "1695962013",
     "end_date": "1696307613"
    }
}'
```

Example Response:

```json
{
  "status": "OK",
  "response": [
    {
      "logs": [
        {
          "action": "Save Profile",
          "details": {
            "Profile Type": "Install App",
            "Operating System": "macOS",
          },
          "username": "Catalog",
          "action_date": "2021-03-01",
          "ip": "127.0.0.1"
        }
      ],
      "rows": "1",
      "page_size": 50,
      "page": 1
    }
  ]
}
```
