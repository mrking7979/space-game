# Rocket Shooter

A fast-paced, top-down space survival game built using Python and the **Arcade** library. Dodge incoming enemies, shoot down hostile ships, and try to survive as long as possible!

## 🚀 Features

* **Fluid Movement:** Smooth WASD controls combined with mouse-aiming for precision combat.
* **Multiple Enemy Types:**
    * **Chaser (Green):** Relentlessly follows you to deal contact damage.
    * **Shooter (Red):** Keeps its distance and fires projectiles your way.
* **Dynamic Combat:** Colliding projectiles (yours and the enemies') will cancel each other out.
* **Health System:** You can take a few hits from bullets, but watch out—crashing into an enemy is much more punishing!

## 🕹️ How to Play

### Controls
| Action | Key / Input |
| :--- | :--- |
| **Move** | `W`, `A`, `S`, `D` |
| **Aim** | Mouse Movement |
| **Shoot** | `Spacebar` |

### Objective
Survival is the name of the game. Destroy enemies to increase your score. The game ends when your health reaches zero.

## 🛠️ Installation & Setup

1.  **Prerequisites:** Ensure you have Python 3.7+ installed.
2.  **Install Arcade:**
    ```bash
    pip install arcade
    ```
3.  **Run the Game:**
    Navigate to the project folder and run:
    ```bash
    python rocket.py
    ```

## 📐 Technical Overview

The game logic is built on a custom game loop using `arcade.Window`. It features:
* **Vector Math:** Uses `math.atan2` and trigonometry for smooth rotation and projectile trajectories.
* **Collision Detection:** Manual distance-based collision checking for pixel-perfect gameplay feel.
* **Cooldown Timers:** Managed via `delta_time` to ensure consistent firing rates regardless of frame rate.

---
*Created by [mrking7999](https://github.com/mrking7979)*
