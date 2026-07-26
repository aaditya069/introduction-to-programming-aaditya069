import os
import random

def erase_file(file_path):
    try:
        # Step 1: Get file size
        file_size = os.path.getsize(file_path)
        
        # Step 2: Overwrite with random data (3 times)
        for i in range(3):
            with open(file_path, 'wb') as f:
                f.write(os.urandom(file_size))
                f.flush()
                os.fsync(f.fileno())
            print(f"Pass {i+1}/3 complete")
        
        # Step 3: Overwrite with zeros (final pass)
        with open(file_path, 'wb') as f:
            f.write(b'\x00' * file_size)
            f.flush()
            os.fsync(f.fileno())
        print("Zero pass complete")
        
        # Step 4: Delete the file
        os.remove(file_path)
        print("File deleted successfully!")
        
    except Exception as e:
        print(f"Error: {e}")
