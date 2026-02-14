# CONTROL YOUR DREAM
# Animated Psychological Horror
# Day 1 – Day 20

import time

def play_music(type):
    if type == "normal":
        print("[🎵 Calm city music plays]")
    elif type == "danger":
        print("[🚨 DANGER SOUND – WRONG ACTION]")
    elif type == "silence":
        print("[🔇 Silence…]")

def scene(day, description, music="normal"):
    print("\n" + "="*40)
    print(f"DAY {day}")
    print("="*40)
    play_music(music)
    print(description)
    time.sleep(1)

# POV: unseen observer in an old city
scene(1, "Life feels normal. People walk, laugh, exist. The POV watches.")
scene(2, "The city repeats itself. Something feels slightly off.")
scene(3, "People talk, but never look at the POV.")
scene(4, "A man appears in dreams. He watches silently.")
scene(5, "Rules are spoken: 'Do as I say.'")
scene(6, "Fear grows. The days reset every night.")
scene(7, "The murderer realizes this is not real life.")
scene(8, "Music glitches. Time feels broken.")
scene(9, "The man promises freedom.")
scene(10, "Trust is formed. A mistake is close.")

scene(11, "A lie is planted.", music="danger")
scene(12, "Reality cracks. People freeze.")
scene(13, "The city decays slowly.")
scene(14, "The POV understands: control is fake.")
scene(15, "A final warning is ignored.", music="danger")

# The betrayal
scene(16, "The murderer wakes up and lies. Does the wrong thing.", music="danger")
scene(17, "Punishment begins. Music distorts.")
scene(18, "People vanish one by one.", music="danger")
scene(19, "Only silence remains.", music="silence")
scene(20, "No escape. The dream owns him.", music="silence")

print("\n🎬 END OF MOVIE")
