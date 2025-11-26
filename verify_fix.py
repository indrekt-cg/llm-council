import sys
import os
import uuid
from unittest.mock import MagicMock

# Mock dotenv
sys.modules["dotenv"] = MagicMock()

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

try:
    from backend import storage
except ImportError:
    # If running from root
    import backend.storage as storage

def test_valid_uuid():
    valid_id = str(uuid.uuid4())
    try:
        path = storage.get_conversation_path(valid_id)
        print(f"SUCCESS: Valid UUID '{valid_id}' accepted. Path: {path}")
    except ValueError as e:
        print(f"FAILURE: Valid UUID '{valid_id}' rejected. Error: {e}")

def test_invalid_uuid():
    invalid_id = "not-a-uuid"
    try:
        storage.get_conversation_path(invalid_id)
        print(f"FAILURE: Invalid UUID '{invalid_id}' accepted.")
    except ValueError as e:
        print(f"SUCCESS: Invalid UUID '{invalid_id}' rejected. Error: {e}")

def test_path_traversal():
    malicious_id = "../../etc/passwd"
    try:
        storage.get_conversation_path(malicious_id)
        print(f"FAILURE: Path traversal '{malicious_id}' accepted.")
    except ValueError as e:
        print(f"SUCCESS: Path traversal '{malicious_id}' rejected. Error: {e}")

if __name__ == "__main__":
    print("Running verification tests...")
    test_valid_uuid()
    test_invalid_uuid()
    test_path_traversal()
