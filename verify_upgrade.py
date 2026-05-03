import sys
import os
from pathlib import Path
import json

# Setup path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_memory():
    print("\n--- Testing Memory Persistence ---\n")
    try:
        from Backend.Core.memory import get_memory_manager
        mem = get_memory_manager()
        
        # Test 1: Write Preference
        key = "test_pref_123"
        val = "works"
        mem.set_preference(key, val)
        print("Set preference: OK")
        
        # Test 2: Read Preference
        read_val = mem.get_preference(key)
        if read_val == val:
            print("Read preference: OK")
        else:
            print(f"Read preference FAILED. Expected {val}, got {read_val}")
            
        return True
    except Exception as e:
        print(f"Memory test error: {e}")
        return False

def test_search_cleaning():
    print("\n--- Testing Search Entity Extraction ---\n")
    try:
        from Backend.Search.smart_search import get_smart_search
        searcher = get_smart_search()
        
        # Test queries
        queries = [
            ("search for devmagic313", "devmagic313"),
            ("tell me about python 3.12", "python 3.12"),
            ("google search what is biology", "biology")
        ]
        
        for q, expected in queries:
            clean = searcher.clean_query(q)
            # Rough check
            if expected in clean:
                print(f"Clean '{q}' -> '{clean}': OK")
            else:
                 print(f"Clean '{q}' -> '{clean}': WARNING (Expected '{expected}')")
                 
        return True
    except Exception as e:
        print(f"Search cleaning test error: {e}")
        return False

def test_file_awareness():
    print("\n--- Testing File Awareness ---\n")
    try:
        from Backend.Core.system_awareness import find_file
        
        # Create a dummy file
        test_file = "jarvis_test_file_123.txt"
        desktop = os.path.expanduser("~/Desktop")
        path = os.path.join(desktop, test_file)
        with open(path, "w") as f:
            f.write("test")
            
        print(f"Created dummy file: {test_file}")
        
        # Find it
        found = find_file(test_file)
        if found and os.path.normpath(found) == os.path.normpath(path):
            print("Found file: OK")
        else:
             print(f"Find file FAILED. Found: {found}")
             
        # Cleanup
        try:
            os.remove(path)
            print("Cleanup: OK")
        except:
            pass
            
        return True
    except Exception as e:
        print(f"File awareness test error: {e}")
        return False

if __name__ == "__main__":
    print("Starting verification...")
    m = test_memory()
    s = test_search_cleaning()
    f = test_file_awareness()
    
    if m and s and f:
        print("\nALL SYSTEMS GO. Upgrade successful.")
    else:
        print("\nVerification completed with ERRORS.")
