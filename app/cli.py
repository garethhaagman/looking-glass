#!/usr/bin/env python3
"""CLI entry point for looking-glass."""

import uvicorn


def main():
    """Run the looking-glass server."""
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    main()
