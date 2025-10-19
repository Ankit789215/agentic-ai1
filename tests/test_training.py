#!/usr/bin/env python3
"""
Test the training functionality
"""

import subprocess
import sys
import time

def test_training():
    """Test if training works"""
    print("Testing APK ML Model Training...")
    print("=" * 50)
    
    try:
        print("Starting training process...")
        start_time = time.time()
        
        result = subprocess.run([
            sys.executable, 'train_apk_models.py'
        ], capture_output=True, text=True, timeout=300)
        
        end_time = time.time()
        duration = end_time - start_time
        
        print(f"Training completed in {duration:.2f} seconds")
        print(f"Return code: {result.returncode}")
        
        # Assert the training subprocess completed successfully
        assert result.returncode == 0, (
            f"Training failed (returncode={result.returncode}). stderr:\n{result.stderr}\nstdout:\n{result.stdout}"
        )
            
    except subprocess.TimeoutExpired:
        pytest_msg = "Training timed out after 5 minutes"
        raise AssertionError(pytest_msg)
    except Exception as e:
        raise AssertionError(f"Error running training: {e}")

if __name__ == "__main__":
    success = test_training()
    if success:
        print("\nTraining test passed!")
    else:
        print("\nTraining test failed!")



