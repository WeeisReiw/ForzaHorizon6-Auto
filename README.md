[Читать на русском языке](README_RU.md)

🏎️ ForzaHorizon6-Auto
The script uses computer vision (OpenCV) for real-time screen analysis and simulates player actions.


⌨️ Controls & Hotkeys (Binds)
The script intercepts keystrokes globally, so the hotkeys will work directly during the game:

F5 - Start

F6 - Stop


⚙️ In-Game Settings
Assisted Steering must be enabled in the game's difficulty settings.


✨ Features
1. Dynamic Navigation: Instantly presses start and restart as soon as the target pixel appears on the screen.

2. Smart Throttle Management: Imitates human input through randomized pauses and micro-releases of the W key.
   

🛠️ How It Works
The script cyclically executes the following algorithm:

1. Waiting for Start: Searches the screen for the race start button (start_race_btn.png) and presses Enter.

2. Active Phase: Begins holding down the gas pedal (W).

3. Trigger Control: Concurrently with driving, checks the screen for the finish menu (finish_menu.png).

4. Fast Restart: Upon finishing, releases the gas, presses X, waits for the confirmation dialog (confirm_yes.png), clicks Enter, and instantly goes for a new lap.
