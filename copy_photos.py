"""
Copy and rename chat-cached celebrity photos to the images folder
"""
import shutil
import os
import glob

SOURCE_DIR = r"C:\Users\windows\.gemini\antigravity\brain\318507a5-db60-4945-a7f4-bc6cc1cb3341"
TARGET_DIR = r"d:\dist\New folder\images"

os.makedirs(TARGET_DIR, exist_ok=True)

# Get all media files sorted by timestamp in filename
media_files = sorted(glob.glob(os.path.join(SOURCE_DIR, "media__*.png")))

print(f"Found {len(media_files)} media files")
for i, f in enumerate(media_files):
    print(f"  {i}: {os.path.basename(f)} ({os.path.getsize(f)//1024}KB)")

# Mapping: index -> celebrity name (based on chronological order of sharing in chat)
# Batch 1 (Step 42): Elon Musk, Lionel Messi, Billie Eilish, Cristiano Ronaldo, Neeraj Chopra
# Batch 2 (Step 43): Taylor Swift, Zendaya, Pedro Pascal, MrBeast, Narendra Modi
# Batch 3 (Step 44): Allu Arjun, Kim Kardashian, Ariana Grande
# Batch 4 (Step 68): Virat Kohli, Amitabh Bachchan, Shah Rukh Khan, Donald Trump, Lady Gaga
# Batch 5 (Step 70): Robert Downey Jr., Drake, Michael Jackson, Beyonce
# Batch 6 (Step 77): Tom Cruise

name_map = [
    "elon_musk",         # 0
    "lionel_messi",      # 1
    "billie_eilish",     # 2
    "cristiano_ronaldo", # 3
    "neeraj_chopra",     # 4
    "taylor_swift",      # 5
    "zendaya",           # 6
    "pedro_pascal",      # 7
    "mrbeast",           # 8
    "narendra_modi",     # 9
    "allu_arjun",        # 10
    "kim_kardashian",    # 11
    "ariana_grande",     # 12
    "virat_kohli",       # 13
    "amitabh_bachchan",  # 14
    "shah_rukh_khan",    # 15
    "donald_trump",      # 16
    "lady_gaga",         # 17
    "robert_downey_jr",  # 18
    "drake",             # 19
    "michael_jackson",   # 20
    "beyonce",           # 21
    "tom_cruise",        # 22
]

if len(media_files) != len(name_map):
    print(f"\n⚠️ Warning: Expected {len(name_map)} files but found {len(media_files)}")
    print("Will map as many as possible...")

count = 0
for i, src_path in enumerate(media_files):
    if i < len(name_map):
        dest_name = f"{name_map[i]}.jpg"
        dest_path = os.path.join(TARGET_DIR, dest_name)
        shutil.copy2(src_path, dest_path)
        print(f"✅ {os.path.basename(src_path)} → {dest_name}")
        count += 1

print(f"\n🎉 Done! Copied {count} photos to {TARGET_DIR}")
