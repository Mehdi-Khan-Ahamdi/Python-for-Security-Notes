# Python for Security Notes

Practical, runnable Python notes built for security engineers, web pentesters, and learners who want code that cuts through noise instead of textbook boilerplate.

Every module pairs concise reference notes with a standalone Python 3 script you can run and adapt immediately during labs, CTF challenges, or routine analysis.

## What Makes These Notes Useful

- **Signal over noise:** Examples focus on real security workflows such as formatting HTTP metadata, triaging status codes, and isolating interesting responses.
- **Copy-ready patterns:** Scripts rely on the Python standard library unless a module explicitly calls for an external package.
- **Quick-fix mindset:** Each module documents the exact syntax and logic traps that silently break quick scripts under time pressure.

## Modules

| Module | Topic | Status |
| --- | --- | --- |
| [01-http-basics-and-filtering](./01-http-basics-and-filtering) | Storing HTTP data (`str`, f-strings, `list`, `dict`), iterating with `for`, filtering status codes (`200`, `302`, `403`, `404`), and common pitfalls | Available |
| `02-http-parsing-and-headers` | Parsing raw HTTP responses, extracting headers, and normalizing URLs | Planned |
| `03-recon-automation` | Automating lightweight endpoint checks, port triage, and structured output | Planned |
| `04-log-filtering-and-triage` | Reading access logs, filtering anomalies, and summarizing noisy event streams | Planned |
| `05-requests-and-session-basics` | Working with live HTTP requests, timeouts, retries, and clean error handling | Planned |

## Running the Scripts

Requires Python 3.8 or newer.

Clone the repository from its GitHub page, enter the directory, and run any module script directly:

```bash
cd Python-for-Security-Notes
python3 01-http-basics-and-filtering/day-01-02-http-response-filtering.py
```

## Scope and Safety

All examples use synthetic hostnames (`example.com`), dummy response headers, and mock port/status lists. No credentials, session cookies, tokens, or personal data belong in this repository. Only run network automation against systems you own or have explicit permission to test.
