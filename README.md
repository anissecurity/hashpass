# HashPass

A lightweight password generator from AnisSecurity. It creates one strong password at a time in your browser using the Web Crypto API.

## Run locally

Run the included Python standard-library server:

```bash
python3 run.py
```

Then open <http://127.0.0.1:8000/>. Stop the server with Ctrl+C. Python only serves the static page; the password generator and 3D/motion effects run in JavaScript in your browser. No extra packages are needed.

You can also open `index.html` directly in a modern browser.

For best security, use a unique password for each account and store it in a trusted password manager. Whether a generated password is accepted depends on the service's password rules.

## Privacy

This static site has no analytics, external scripts, or password-related network requests. Passwords are generated locally and are cleared when you use the Clear button or close the page. The local Python server binds only to `127.0.0.1`.

&copy; 2026 AnisSecurity
