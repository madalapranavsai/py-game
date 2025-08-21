
# Maze Game 🎮

A fun **maze-based survival game** built with [Pygame](https://www.pygame.org/).  
The player navigates through a randomly generated maze, avoiding collisions and trying to reach the goal.  

---

## 🚀 Features
- Random **maze generation** using recursive backtracking.  
- Adjustable **difficulty levels**.  
- **Lives system** (start with 5 lives).  
- **Score tracking**.  
- Background music and sound effects (collision, tick, etc.).  
- Home screen with menu options (Start, Exit, Instructions).  

---

## 📦 Requirements
Make sure you have Python 3 installed. Then install the dependencies:

bash
pip install pygame

Also, place the following audio files in the project directory:
	•	sound.mp3 → background music
	•	coll.mp3 → collision sound
	•	tick.mp3 → movement sound



▶️ How to Play
	1.	Run the game python game.py


  	From the home screen:
	•	Press SPACE → Start the game
	•	Press ESC → Exit the game
	•	Press I → View instructions
	•	Select difficulty level before starting
	3.	Controls:
	•	Arrow keys → Move player
	•	Avoid hitting walls (loses 1 life).
	•	Reach the finish position to win.



🛠️ Project Structure

game.py         # Main game file
sound.mp3       # Background music
coll.mp3        # Collision sound
tick.mp3        # Tick/move sound


⸻

🎯 Future Improvements
	•	Add multiple maze sizes per difficulty.
	•	Introduce enemies or moving obstacles.
	•	Save high scores.
	•	Add multiplayer mode.

