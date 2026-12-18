#!/usr/bin/env python3
"""Serve the HashPass static site locally using only Python's standard library."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ADDRESS = ("127.0.0.1", 8000)
Handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT))

if __name__ == "__main__":
    with ThreadingHTTPServer(ADDRESS, Handler) as server:
        print(f"HashPass running at http://{ADDRESS[0]}:{ADDRESS[1]}/ (Ctrl+C to stop)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nHashPass stopped.")
