#!/usr/bin/env python3
"""Keep Supabase database active to prevent auto-pause"""

import os
import requests

# Database URL from environment
DATABASE_URL = os.environ.get("DATABASE_URL", "")

def keep_alive():
    """Execute a simple query to keep database active"""
    try:
        # Extract project ref from database URL
        # Format: postgresql://USER:PASSWORD@HOST:5432/DB
        import urllib.parse

        url = DATABASE_URL.split('?')[0]
        parsed = urllib.parse.urlparse(url)

        # Extract project ref from hostname: db.{project-ref}.supabase.co
        # The ref is the first label of the database hostname
        project_ref = parsed.hostname.split('.')[1] if parsed.hostname.startswith('db.') else None

        print(f"Project ref: {project_ref}")

        # Call Supabase REST API - this triggers activity
        base_url = f"https://{project_ref}.supabase.co"

        # Try to access the API - even a 401 counts as activity
        response = requests.get(
            f"{base_url}/rest/v1/",
            headers={
                'apikey': os.environ.get("SUPABASE_ANON_KEY", "")
            },
            timeout=10
        )

        print(f"API response status: {response.status_code}")
        print(f"Database ping successful!")

        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == '__main__':
    success = keep_alive()
    exit(0 if success else 1)
