"""Day 1-2: Practical HTTP data formatting and response filtering.

Demonstrates how to store target metadata, iterate over observed HTTP status
codes, and filter out noisy 404 responses using only the Python standard library.
"""


def main() -> None:
    target_host = "example.com"
    ports = [22, 80, 443, 3306, 8080]
    headers = {
        "Server": "nginx",
        "Content-Type": "text/html; charset=UTF-8",
        "X-Frame-Options": "DENY",
    }

    print("=== Target Summary ===")
    print(f"Host: {target_host}")
    print(f"Server header: {headers['Server']}")
    print(f"Security header (X-Frame-Options): {headers['X-Frame-Options']}")
    print(f"First port in list: {ports[0]}")
    print(f"All candidate ports: {ports}")
    print()

    observed_responses = [
        ("/robots.txt", 200),
        ("/admin", 302),
        ("/config.bak", 403),
        ("/missing-asset", 404),
        ("/api/health", 200),
        ("/deprecated-login", 404),
        ("/server-status", 403),
        ("/teapot", 418),
    ]

    print("=== Filtered Response Triage (404s Dropped) ===")
    for path, status in observed_responses:
        if status == 200:
            print(f"[200 OK]       {path}")
        elif status == 302:
            print(f"[302 REDIRECT] {path}")
        elif status == 403:
            print(f"[403 FORBIDDEN] {path}")
        elif status == 404:
            continue
        else:
            print(f"[{status} REVIEW]  {path}")
    print()

    print("=== Actionable Hits (200 or 302) ===")
    for path, status in observed_responses:
        if status == 200 or status == 302:
            print(f"Priority check -> {path} (status {status})")
    print()

    print("=== First Reachable Endpoint (break example) ===")
    for path, status in observed_responses:
        if status == 200:
            print(f"First 200 response: {path}")
            break


if __name__ == "__main__":
    main()
