# First Steps - How to make a Request using the API

To use the Mosyle API you need to enable this feature in the API profile page (Organization > API Integration > enable the profile).

Once enabled you will see your access token and make requests to the endpoint "https://businessapi.mosyle.com/v1", every request will have some required parameters as well as optional parameters. The Mosyle API supports the POST request method. All API responses are structured in JSON format.

If your current API integration is using Basic Authentication, please create a new API Token to use JWT Authentication as Basic Authentication has been deprecated.

**JWT Authentication**

First, make a request to the Mosyle API endpoint "**/login** " including the email and password in the body of the request and the access token in the header.

Example request:

```bash
curl --include --location 'https://businessapi.mosyle.com/v1/login' \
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

The response will contain a Bearer Token as a JSON Web Token (JWT) in the header which will be needed for subsequent requests. The token will _expire every 24 hours_ and will need to be renewed.

When accessing any other Mosyle API endpoints, include the string "Bearer" followed by the JWT in the request header along with the access token.

**Note:** If you are using PowerShell, you will need to utilize 'Invoke-WebRequest' to view the Bearer token to then parse or copy/paste it as necessary.

The following snippet will be used in all subsequent requests:

```bash
curl --location 'https://businessapi.mosyle.com/v1' \
--header 'Content-Type: application/json' \
--header 'accessToken: Access_Token' \
--header 'Authorization: Bearer Bearer_Token' \
```

For more examples with other languages and to test the API, [click here to download the API sample file](https://mybusiness.mosyle.com/downloads/api-docs/API%20Business.json). (Compatible with Postman and Insomnia).

Attention: You must change the environment variables and provide your API Token Access, Email and Password when you open the sample archive on Postman or Insomnia.

Check out the next articles to learn more about the endpoints **/users**, **/devices**, **/usergroups**, **/devicegroups** and their **operations**.
