import tkinter as tk
from tkinter import font
import time
import random

class StrangerThingsGame:
    def __init__(self, root):
        self.root = root
        self.root.title("STRANGER THINGS: THE SACRIFICE")
        self.root.geometry("900x700")
        self.root.configure(bg="#000000")
        
        # Stranger Things Theme Colors
        self.bg_color = "#000000"
        self.fg_color = "#E50914" # Netflix Red / Stranger Things Red
        self.flash_color = "#FFFFFF" # Lightning flash color
        
        try:
            self.font_title = font.Font(family="Courier New", size=48, weight="bold")
            self.font_text = font.Font(family="Courier New", size=16, weight="bold")
            self.font_timers = font.Font(family="Courier New", size=20, weight="bold")
            self.font_action = font.Font(family="Courier New", size=24, weight="bold", slant="italic")
        except:
            self.font_title = ("Arial", 48, "bold")
            self.font_text = ("Arial", 16, "bold")
            self.font_timers = ("Arial", 20, "bold")
            self.font_action = ("Arial", 24, "bold", "italic")
            
        # Title
        self.title_label = tk.Label(root, text="STRANGER THINGS", font=self.font_title, bg=self.bg_color, fg=self.fg_color)
        self.title_label.pack(pady=30)
        
        # Action/Chasing Text (hidden initially)
        self.action_label = tk.Label(root, text="RUN!", font=self.font_action, bg=self.bg_color, fg=self.fg_color)
        
        # Text Area for the story
        self.text_area = tk.Text(root, bg=self.bg_color, fg=self.fg_color, font=self.font_text, wrap=tk.WORD, 
                                 state=tk.DISABLED, bd=0, highlightthickness=0, width=70, height=12)
        self.text_area.pack(padx=40, pady=10)
        
        # Timer Label
        self.timer_label = tk.Label(root, text="", font=self.font_timers, bg=self.bg_color, fg="#FFFFFF")
        self.timer_label.pack(pady=10)
        
        # Buttons Frame
        self.button_frame = tk.Frame(root, bg=self.bg_color)
        self.button_frame.pack(pady=20)
        
        # Button styling
        btn_style = {
            "font": self.font_text,
            "bg": "#111111",
            "fg": self.fg_color,
            "activebackground": self.fg_color,
            "activeforeground": "#000000",
            "width": 25,
            "bd": 3,
            "relief": tk.RAISED,
            "cursor": "crosshair"
        }
        
        self.btn_a = tk.Button(self.button_frame, text="A", command=lambda: self.make_choice("A"), **btn_style)
        self.btn_b = tk.Button(self.button_frame, text="B", command=lambda: self.make_choice("B"), **btn_style)
        
        # Initial Game State
        self.mike_dead = False
        self.eleven_captured = False
        self.has_bat = False
        self.current_state = "START"
        
        self.timer_id = None
        self.time_left = 0
        self.shake_id = None
        self.flash_id = None
        
        # Environmental Effects
        self.is_flashing = False
        self.is_shaking = False

        # Start game sequence
        self.root.after(1000, self.thunder_flash)
        self.root.after(1500, self.start_game)

    def trigger_shake(self, intensity=5, duration=500):
        if not self.is_shaking:
            self.is_shaking = True
            end_time = time.time() + (duration / 1000)
            self._shake_window(intensity, end_time)

    def _shake_window(self, intensity, end_time):
        if time.time() < end_time:
            x_offset = random.randint(-intensity, intensity)
            y_offset = random.randint(-intensity, intensity)
            
            # Get current geometry
            geom = self.root.geometry()
            size, x, y = geom.split('+')
            x = int(x) + x_offset
            y = int(y) + y_offset
            
            self.root.geometry(f"{size}+{x}+{y}")
            self.shake_id = self.root.after(20, self._shake_window, intensity, end_time)
        else:
            self.is_shaking = False

    def thunder_flash(self, count=3):
        if count > 0:
            # Flash bright
            self.root.configure(bg=self.flash_color)
            self.title_label.configure(bg=self.flash_color, fg="#000000")
            self.text_area.configure(bg=self.flash_color, fg="#000000")
            self.timer_label.configure(bg=self.flash_color, fg="#000000")
            
            self.root.update()
            
            # Play a short blocking sleep for the 'bolt'
            time.sleep(random.uniform(0.05, 0.15))
            
            # Revert to dark
            self.root.configure(bg=self.bg_color)
            self.title_label.configure(bg=self.bg_color, fg=self.fg_color)
            self.text_area.configure(bg=self.bg_color, fg=self.fg_color)
            self.timer_label.configure(bg=self.bg_color, fg="#FFFFFF")
            
            # Trigger window shake matching thunder
            self.trigger_shake(intensity=10, duration=300)
            
            # Next flash
            self.flash_id = self.root.after(random.randint(100, 400), self.thunder_flash, count-1)

    def heartbeat_effect(self, text, duration=2000):
        self.action_label.config(text=text)
        self.action_label.pack(pady=5)
        self._pulse_text(duration, True)

    def _pulse_text(self, time_left, growing):
        if time_left <= 0:
            self.action_label.pack_forget()
            return
            
        current_size = self.font_action.cget("size")
        if growing:
            new_size = current_size + 2
            if new_size >= 34: growing = False
        else:
            new_size = current_size - 2
            if new_size <= 24: growing = True
            
        self.font_action.config(size=new_size)
        self.root.after(50, self._pulse_text, time_left - 50, growing)

    def slow_print(self, text, delay=35, end="\n\n", glitch=False):
        self.text_area.config(state=tk.NORMAL)
        for char in text:
            # Random stutter effect if glitch is true
            if glitch and random.random() < 0.05:
                time.sleep(0.2)
                self.trigger_shake(intensity=2, duration=100)
                
            self.text_area.insert(tk.END, char)
            self.text_area.see(tk.END)
            self.root.update()
            time.sleep(delay / 1000.0)
            
        self.text_area.insert(tk.END, end)
        self.text_area.see(tk.END)
        self.text_area.config(state=tk.DISABLED)

    def clear_text(self):
        self.text_area.config(state=tk.NORMAL)
        self.text_area.delete(1.0, tk.END)
        self.text_area.config(state=tk.DISABLED)

    def show_buttons(self, text_a, text_b):
        self.btn_a.config(text=text_a, state=tk.NORMAL)
        self.btn_b.config(text=text_b, state=tk.NORMAL)
        self.btn_a.pack(side=tk.LEFT, padx=20, pady=10)
        self.btn_b.pack(side=tk.RIGHT, padx=20, pady=10)

    def hide_buttons(self):
        self.btn_a.pack_forget()
        self.btn_b.pack_forget()

    def update_timer(self):
        if self.time_left > 0:
            # Urgent flashing timer when time $< 4
            if self.time_left <= 3:
                self.timer_label.config(fg="#FF0000", font=("Courier New", 22, "bold"))
                if self.time_left % 2 == 1:
                    self.trigger_shake(intensity=4, duration=200)
            else:
                self.timer_label.config(fg="#FFFFFF", font=self.font_timers)
                
            self.timer_label.config(text=f"!!! DECIDE IN {self.time_left} SECONDS !!!")
            self.time_left -= 1
            self.timer_id = self.root.after(1000, self.update_timer)
        else:
            self.timer_label.config(text="!!! TOO LATE !!!", fg="#FF0000")
            self.btn_a.config(state=tk.DISABLED)
            self.btn_b.config(state=tk.DISABLED)
            self.thunder_flash(count=1)
            self.trigger_shake(intensity=15, duration=1000)
            self.root.after(1000, lambda: self.make_choice("TOO_LATE"))

    def start_game(self):
        self.clear_text()
        self.heartbeat_effect("*THUMP* *THUMP*", 1500)
        self.slow_print("--- THE SACRIFICE ---", delay=50, end="\n", glitch=True)
        self.slow_print("You are sprinting down the flickering halls of Hawkins High.")
        self.root.after(100, lambda: self.thunder_flash(1))
        self.slow_print("The Demogorgon is right behind you. You can hear its screech.", glitch=True)
        
        self.trigger_shake(intensity=8, duration=600)
        
        self.slow_print("To your LEFT (A), Mike is trapped under a bleeding locker.")
        self.slow_print("To your RIGHT (B), Government Agents are dragging Eleven away.")
        
        self.current_state = "CHOICE1"
        self.show_buttons("Lunge for Mike (A)", "Chase Eleven (B)")
        self.time_left = 6
        self.update_timer()

    def make_choice(self, choice):
        if self.current_state == "CHOICE1":
            if self.timer_id:
                self.root.after_cancel(self.timer_id)
                self.timer_id = None
            self.timer_label.config(text="")
            self.hide_buttons()
            
            if choice == "TOO_LATE":
                self.heartbeat_effect("THE DEMOGORGON CATCHES YOU", 3000)
                self.slow_print("You hesitated. The beast lunges. Claws rip into your chest. Everything goes completely dark... GAME OVER.", delay=60, glitch=True)
                return
            elif choice == "B":
                self.mike_dead = True
                self.trigger_shake(intensity=5, duration=400)
                self.slow_print("You abandon Mike and sprint at the Agents. You grab Eleven!", glitch=True)
                self.slow_print("But behind you, Mike's scream is abruptly cut short. He is GONE.", delay=70)
            elif choice == "A":
                self.eleven_captured = True
                self.trigger_shake(intensity=5, duration=400)
                self.slow_print("You dive at the locker, hauling it off Mike with terrifying strength!", glitch=True)
                self.slow_print("But you watch helplessly as the Agents throw Eleven into a black van and speed off.", delay=50)
                
            self.root.after(2000, self.scene_two)
            
        elif self.current_state == "CHOICE2":
            self.hide_buttons()
            if choice == "A":
                self.has_bat = True
                self.heartbeat_effect("*SWING*", 1000)
                self.slow_print("You heft the nail-bat. It feels heavy and lethal.")
                self.slow_print("But you are wandering completely blind into the fog...", glitch=True)
            elif choice == "B":
                self.has_bat = False
                self.slow_print("The magnetic needle spins erratically, then points toward the Lab.")
                self.slow_print("You are moving in the right direction, but you are totally defenseless.", glitch=True)
                
            self.root.after(2000, self.final_reveal)

    def scene_two(self):
        self.clear_text()
        self.thunder_flash(count=2)
        self.slow_print("--- THE MIRKWOOD WOODS ---", delay=40, glitch=True)
        self.heartbeat_effect("KEEP RUNNING", 2000)
        self.slow_print("You burst out the back doors into the freezing woods. The fog is thick.")
        self.trigger_shake(intensity=3, duration=800)
        self.slow_print("Branches whip your face. Something is hunting you in the trees.")
        self.slow_print("You trip and fall. On the ground you see Steve's Nail-Bat and Dustin's Compass.", glitch=True)
        
        self.current_state = "CHOICE2"
        self.show_buttons("Grab the Nail-Bat (A)", "Take the Compass (B)")

    def final_reveal(self):
        self.clear_text()
        self.thunder_flash(count=4)
        self.trigger_shake(intensity=12, duration=1500)
        self.slow_print("--- THE FINAL STAND ---", delay=80)
        
        if self.mike_dead and self.has_bat:
            self.slow_print("You furiously swing your bat at the monster leaping from the darkness!", glitch=True)
            self.slow_print("It connects, but without Mike's strategic plan, you are cornered and overwhelmed.", delay=60)
            self.title_label.config(text="ENDING: THE LONELY WARRIOR", font=("Courier New", 32, "bold"))
            self.title_label.config(fg="#FF0000")
            
        elif self.eleven_captured and not self.has_bat:
            self.slow_print("You successfully navigated the fog and reached the perimeter of Hawkins Lab.")
            self.slow_print("But without Eleven's telekinesis to blast the doors, armed guards surround and capture you.", delay=60)
            self.title_label.config(text="ENDING: THE PRISONER", font=("Courier New", 32, "bold"))
            self.title_label.config(fg="#FF0000")
            
        else:
            self.slow_print("You survived the nightmare of the upside-down crossing.", delay=50)
            self.slow_print("But the agonizing guilt of the friend you sacrificed will haunt you forever...", glitch=True)
            self.title_label.config(text="ENDING: THE SURVIVOR'S BURDEN", font=("Courier New", 30, "bold"))
            self.title_label.config(fg="#880000")

        self.heartbeat_effect("IT IS FINISHED", 4000)
        self.slow_print("\nClick anywhere or close the window to exit.", delay=50)
        self.root.bind("<Button-1>", lambda e: self.root.destroy())

if __name__ == "__main__":
    root = tk.Tk()
    app = StrangerThingsGame(root)
    root.mainloop()