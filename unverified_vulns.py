import os
import random
import requests
import yaml

# The AI will find these, but your regex engine doesn't have rules for them yet, so they will be UNVERIFIED.
# This forces the Risk Engine to output REVIEW.

def get_weak_random():
    # VULNERABILITY: Insecure Randomness (no regex rule)
    # Python's random module is not cryptographically secure.
    return random.randint(1000, 9999)

def fetch_url_insecurely(url):
    # VULNERABILITY: SSRF (no regex rule)
    # No URL validation before making the request.
    response = requests.get(url, verify=False) # Also triggers unverified SSL
    return response.text

def process_data(data):
    # VULNERABILITY: Mass Assignment (no regex rule)
    # Directly updating __dict__ with untrusted input.
    class User:
        def __init__(self, **kwargs):
            self.__dict__.update(kwargs)
    return User(**data)