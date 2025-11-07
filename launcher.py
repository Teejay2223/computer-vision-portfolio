"""
PROJECT LAUNCHER - CV Learning Day 1
====================================
Quick menu to launch your computer vision projects.
No more hunting for filenames!
"""

import os
import subprocess
import sys

# ANSI color codes for pretty terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print fancy header"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*60}")
    print(f"🤖  COMPUTER VISION PROJECT LAUNCHER  🤖")
    print(f"{'='*60}{Colors.END}\n")

def print_menu():
    """Display project menu"""
    projects = [
        ("1", "test_camera.py", "📷 Test Camera", "Basic camera capture"),
        ("2", "draw_on_image.py", "✏️  Draw on Image", "Drawing primitives"),
        ("3", "face_detect.py", "😊 Face Detection", "Haar Cascade detector"),
        ("4", "hand_tracking.py", "✋ Hand Tracking", "MediaPipe landmarks"),
        ("5", "color_tracker.py", "🎨 Color Tracker", "HSV object tracking (NEW!)"),
        ("6", "contours_basic.py", "🔍 Contours", "Edge detection basics"),
        ("7", "detect_rectangles.py", "⬜ Rectangle Detection", "Shape recognition"),
        ("8", "real_block_test.py", "🎁 Block Detection (CV)", "Classical approach"),
        ("9", "TEST_YOLO.py", "🧠 Block Detection (YOLO)", "Deep learning approach"),
        ("10", "train_blocks.py", "🏋️  Train YOLO", "Train custom model"),
    ]
    
    print(f"{Colors.BOLD}Choose a project to run:{Colors.END}\n")
    
    for num, filename, name, desc in projects:
        # Check if file exists
        exists = "✅" if os.path.exists(filename) else "❌"
        
        if num == "5":  # Highlight new project
            print(f"{Colors.GREEN}{exists} [{num}] {name}{Colors.END}")
            print(f"    {Colors.YELLOW}└─ {desc} ⭐ TRY THIS!{Colors.END}\n")
        else:
            print(f"{exists} [{num}] {name}")
            print(f"    └─ {desc}\n")
    
    print(f"{Colors.BOLD}[11] 📚 Open Learning Roadmap{Colors.END}")
    print(f"    └─ View your complete learning path\n")
    
    print(f"{Colors.BOLD}[12] 📖 Open README{Colors.END}")
    print(f"    └─ Project documentation\n")
    
    print(f"{Colors.RED}[q] ❌ Quit{Colors.END}\n")
    print("="*60)

def run_project(filename):
    """Run a Python script"""
    if not os.path.exists(filename):
        print(f"\n{Colors.RED}Error: {filename} not found!{Colors.END}")
        input("\nPress Enter to continue...")
        return
    
    print(f"\n{Colors.GREEN}🚀 Launching {filename}...{Colors.END}")
    print(f"{Colors.YELLOW}Press 'q' in the window to quit most apps{Colors.END}\n")
    
    try:
        # Run the script
        subprocess.run([sys.executable, filename])
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Interrupted by user{Colors.END}")
    except Exception as e:
        print(f"\n{Colors.RED}Error: {e}{Colors.END}")
    
    input(f"\n{Colors.CYAN}Press Enter to return to menu...{Colors.END}")

def open_file(filename):
    """Open a file in default editor"""
    if not os.path.exists(filename):
        print(f"\n{Colors.RED}Error: {filename} not found!{Colors.END}")
        input("\nPress Enter to continue...")
        return
    
    try:
        if os.name == 'nt':  # Windows
            os.startfile(filename)
        else:  # macOS/Linux
            subprocess.run(['open' if sys.platform == 'darwin' else 'xdg-open', filename])
        print(f"\n{Colors.GREEN}✅ Opened {filename}{Colors.END}")
    except Exception as e:
        print(f"\n{Colors.RED}Error: {e}{Colors.END}")
    
    input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")

def show_tips():
    """Show helpful tips"""
    tips = [
        "💡 Tip: Start with color_tracker.py to learn HSV color detection!",
        "💡 Tip: Use cv2.imshow() at each step to debug your pipeline",
        "💡 Tip: Check README.md for common issues and solutions",
        "💡 Tip: The learning roadmap has week-by-week projects planned",
        "💡 Tip: Don't rush! Master each concept before moving forward",
    ]
    import random
    return random.choice(tips)

def main():
    """Main menu loop"""
    # File mapping
    files = {
        "1": "test_camera.py",
        "2": "draw_on_image.py",
        "3": "face_detect.py",
        "4": "hand_tracking.py",
        "5": "color_tracker.py",
        "6": "contours_basic.py",
        "7": "detect_rectangles.py",
        "8": "real_block_test.py",
        "9": "TEST_YOLO.py",
        "10": "train_blocks.py",
        "11": "LEARNING_ROADMAP.md",
        "12": "README.md",
    }
    
    while True:
        clear_screen()
        print_header()
        print(f"{Colors.CYAN}{show_tips()}{Colors.END}\n")
        print_menu()
        
        choice = input(f"{Colors.BOLD}Enter your choice: {Colors.END}").strip().lower()
        
        if choice == 'q':
            print(f"\n{Colors.GREEN}👋 Happy learning! Keep coding!{Colors.END}\n")
            break
        
        if choice in files:
            filename = files[choice]
            if choice in ["11", "12"]:  # Markdown files
                open_file(filename)
            else:  # Python files
                run_project(filename)
        else:
            print(f"\n{Colors.RED}Invalid choice! Please try again.{Colors.END}")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Exiting...{Colors.END}\n")
