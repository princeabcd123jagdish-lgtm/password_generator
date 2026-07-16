import tkinter as tk
import random

# ==============================
# 50 Different Truths
# ==============================
truths = [
"What is your biggest fear?",
"What is your most embarrassing moment?",
"Who was your first crush?",
"Have you ever lied to get out of trouble?",
"What is your worst habit?",
"What is your biggest insecurity?",
"Have you ever cheated in a test?",
"What is your biggest regret?",
"What is a secret you never told anyone?",
"Have you ever been rejected?",
"What is your guilty pleasure?",
"What is the weirdest dream you've had?",
"Who do you text the most?",
"What is your biggest weakness?",
"Have you ever broken someone's trust?",
"What is your biggest goal in life?",
"Have you ever cried in public?",
"What is your biggest addiction?",
"Who do you envy secretly?",
"What is your worst fear about the future?",
"Have you ever stalked someone online?",
"What is your most childish habit?",
"What lie do you tell most often?",
"What is your biggest turn-off?",
"What is something you're ashamed of?",
"Have you ever been jealous of a friend?",
"What is your worst memory?",
"What is your hidden talent?",
"What is the most awkward situation you faced?",
"Have you ever pretended to like someone?",
"What is your biggest fantasy?",
"Who do you miss right now?",
"What is your biggest achievement?",
"What is your worst date experience?",
"Have you ever ghosted someone?",
"What is your biggest dream?",
"What is your biggest fear in relationships?",
"Have you ever spread a rumor?",
"What is your biggest pet peeve?",
"What is something you regret saying?",
"Have you ever lied to your parents?",
"What is your biggest failure?",
"What is your biggest crush story?",
"What is your worst habit when angry?",
"What is something you wish you could change?",
"Have you ever snooped through someone's phone?",
"What is your biggest motivation?",
"What is your biggest secret fear?",
"What is the most embarrassing thing in your gallery?",
"What is one thing nobody knows about you?"
]


dares = [
"Sing a song loudly for 30 seconds!",
"Do 20 push-ups!",
"Dance without music for 1 minute!",
"Imitate a teacher for 1 minute!",
"Talk in a funny accent for 2 minutes!",
"Act like a baby for 1 minute!",
"Do 30 jumping jacks!",
"Tell a joke and make everyone laugh!",
"Call a friend and say 'I miss you!'",
"Do a silly walk across the room!",
"Make a funny face for 30 seconds!",
"Act like a robot!",
"Do a runway walk like a model!",
"Talk without closing your mouth for 1 minute!",
"Do 15 squats!",
"Imitate your best friend!",
"Sing without moving your lips!",
"Act like a superhero!",
"Do a dramatic movie scene!",
"Say the alphabet backwards!",
"Speak in rhymes for 2 minutes!",
"Act like your crush!",
"Do 10 sit-ups!",
"Talk in slow motion for 1 minute!",
"Pretend to cry dramatically!",
"Do your best villain impression!",
"Make up a short rap about someone here!",
"Act like a news reporter!",
"Balance on one leg for 30 seconds!",
"Do a Bollywood dance step!",
"Say a tongue twister 5 times fast!",
"Act like a monkey!",
"Talk in whisper for 2 minutes!",
"Do 25 claps as fast as possible!",
"Roast yourself in 3 sentences!",
"Pretend you won an award and give a speech!",
"Do your best cartoon character voice!",
"Act like you are in a horror movie!",
"Do a plank for 30 seconds!",
"Imitate a celebrity!",
"Speak like a king or queen!",
"Do a funny laugh for 30 seconds!",
"Act like you are invisible!",
"Do 20 high knees!",
"Compliment everyone in the room!",
"Pretend to faint dramatically!",
"Do a yoga pose for 30 seconds!",
"Make an animal sound for 1 minute!",
"Walk like a zombie!",
"Act like your favorite movie character!"
]

participants = []
current_player = None

# ==============================
# Functions
# ==============================

def add_player():
    name = name_entry.get()
    if name != "":
        participants.append(name)
        player_list.insert(tk.END, name)
        name_entry.delete(0, tk.END)

def spin_bottle():
    global current_player
    if participants:
        current_player = random.choice(participants)
        result_label.config(text=f"Bottle stopped at:\n{current_player} 🎉")
    else:
        result_label.config(text="Add participants first!")

def show_truth():
    if current_player:
        question = random.choice(truths)
        result_label.config(text=f"{current_player} - TRUTH:\n\n{question}")

def show_dare():
    if current_player:
        task = random.choice(dares)
        result_label.config(text=f"{current_player} - DARE:\n\n{task}")

# ==============================
# GUI Setup
# ==============================

root = tk.Tk()
root.title("Truth & Dare Game")
root.geometry("600x600")
root.config(bg="#111111")

title = tk.Label(root, text="🎯 Truth & Dare Game 🎯",
                 font=("Arial", 22, "bold"),
                 fg="white", bg="#111111")
title.pack(pady=10)

name_entry = tk.Entry(root, font=("Arial", 14))
name_entry.pack(pady=5)

add_btn = tk.Button(root, text="Add Participant",
                    command=add_player,
                    bg="#00cc66", fg="black", width=20)
add_btn.pack(pady=5)

player_list = tk.Listbox(root, height=6)
player_list.pack(pady=10)

spin_btn = tk.Button(root, text="🎲 Spin Bottle",
                     command=spin_bottle,
                     bg="#3399ff", fg="white", width=20)
spin_btn.pack(pady=10)

truth_btn = tk.Button(root, text="Truth",
                      command=show_truth,
                      bg="#ffaa00", fg="black", width=15)
truth_btn.pack(pady=5)

dare_btn = tk.Button(root, text="Dare",
                     command=show_dare,
                     bg="#ff3333", fg="white", width=15)
dare_btn.pack(pady=5)

result_label = tk.Label(root,
                        text="",
                        wraplength=500,
                        font=("Arial", 14),
                        fg="white",
                        bg="#111111",
                        justify="center")
result_label.pack(pady=20)

root.mainloop()
