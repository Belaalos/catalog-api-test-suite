# Things I noticed while testing

- `GET /auth/me` with a malformed token returns **500** instead of 401. Expected: a client error for a bad token. The test only asserts status >= 400 so the suite stays green, but this should be reported.
- The requests `Session` keeps the cookie set by `/auth/login`, so `/auth/me` without a header returned 200 in my first run. The "no token" tests now use a plain `requests.get`.
- Write endpoints (`POST`, `PUT`, `DELETE` on carts) do not store anything. Tests only check the response.
