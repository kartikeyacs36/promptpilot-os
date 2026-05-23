# Professional API Testing Workflow: GitHub REST API

Before we ever write Python code to hit an API, backend engineers test the endpoints manually using a tool like **Postman** (or Insomnia/cURL). This isolates issues: if the code fails later, you know it's a Python bug, not an API issue.

## 1. The Target
We want to pull a developer's profile data.
- **Endpoint:** `GET https://api.github.com/users/{{username}}`

## 2. Testing in Postman
1. **Method:** Set dropdown to `GET`.
2. **URL:** Paste `https://api.github.com/users/octocat` (octocat is GitHub's mascot).
3. **Headers:** 
   - Add Key: `Accept`, Value: `application/vnd.github.v3+json`. This tells GitHub we want JSON format, specifically version 3 of their API.
4. **Click Send.**

## 3. Inspecting the Response
Look at the bottom pane in Postman.
- **Status Code:** You should see `200 OK`.
- **Time/Size:** Note how fast it took (e.g., 150ms).
- **Body (JSON):**
  ```json
  {
      "login": "octocat",
      "id": 583231,
      "public_repos": 8,
      "followers": 11000,
      "company": "@github"
  }
  ```
  *Notice exactly what keys exist. We will use `login`, `public_repos`, etc. in our Python code.*

## 4. Error Handling Scenarios in Postman
Good engineers don't just test the "happy path." We test failures.

### Scenario A: Invalid Username (404 Not Found)
1. Change URL to `https://api.github.com/users/some_fake_name_1234567890`.
2. Click Send.
3. Observe **Status:** `404 Not Found`. 
4. The body returns `{"message": "Not Found"}`. Our Python code must handle 404s gracefully.

### Scenario B: Rate Limiting (403 Forbidden)
GitHub Public API limits unauthenticated requests to 60 per hour.
- If you hit this limit, the status becomes `403 Forbidden`.
- Check the **Headers** tab in the Postman response. You'll see `x-ratelimit-remaining: 0`.

## 5. Transition to Python
Now that we understand the URL, the Method (GET), the Headers, the expected JSON, and the Error Codes (404, 403), we can write our `integrations/github_api.py` with 100% confidence using the `requests` library.
