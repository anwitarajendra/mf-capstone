import os
import subprocess
import sys

def run_script(script_path):
    """Helper function to execute a python script cleanly."""
    print(f"\n[RUNNING] {os.path.basename(script_path)}...")
    try:
        # Runs the script and streams output to terminal
        result = subprocess.run([sys.executable, script_path], check=True, text=True)
        print(f"[SUCCESS] {os.path.basename(script_path)} executed flawlessly.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Command failed while executing {script_path}: {e}")
        return False

def main():
    print("=" * 60)
    print("     BLUESTOCK MUTUAL FUND CAPSTONE: MASTER PIPELINE      ")
    print("=" * 60)

    # Find paths relative to this root script
    base_dir = os.path.dirname(os.path.abspath(__file__))
    scripts_dir = os.path.join(base_dir, 'scripts')
    
    # The absolute sequence of your data ecosystem
    pipeline_scripts = [
        os.path.join(scripts_dir, 'etl_pipeline.py'),
        os.path.join(scripts_dir, 'live_nav_fetch.py'),
        os.path.join(scripts_dir, 'recommender.py')
    ]
    
    # Execute each script in order
    for script in pipeline_scripts:
        if os.path.exists(script):
            success = run_script(script)
            if not success:
                print(f"\n[HALT] Pipeline stopped early due to an error in {os.path.basename(script)}.")
                return
        else:
            print(f"[ERROR] Missing critical file: {script}")
            return

    print("\n" + "=" * 60)
    print("         MASTER DATA PIPELINE EXECUTION COMPLETE          ")
    print("=" * 60)

if __name__ == '__main__':
    main()