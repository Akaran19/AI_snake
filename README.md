# AI Snake Game

This project implements an AI-powered Snake game using reinforcement learning (Q-learning) with a neural network. The agent learns to navigate the snake to eat food while avoiding collisions, utilizing techniques like target networks and prioritized experience replay.

## Features

- **Reinforcement Learning**: Q-learning with a neural network ([`Linear_QNet`](src/snake_rl/model.py)) to train the agent.
- **Game Environment**: Custom Snake game ([`SnakeGameAI`](src/snake_rl/game.py)) with rewards for approaching food and penalties for loops.
- **Training**: Experience replay and target network updates for stable learning ([`QTrainer`](src/snake_rl/model.py)).
- **Visualization**: Plot training progress ([`plot`](src/snake_rl/utils.py)).
- **Headless Training**: Supports training without display for efficiency.

## Installation

1. Clone or download the project.
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

## Usage

- **Train the AI**: Run `python bin/train.py` to start training. The model saves periodically to `checkpoints/model.pth`.
- **Play the Game**: Run `python bin/play.py` to play with the trained model. Modify [`SnakeGameAI`](src/snake_rl/game.py) to enable display (`display=True`) for visualization.
- **View Results**: Training plots are saved as `plot_*.png` in the root directory.

## Files Overview

- [`src/snake_rl/agent.py`](src/snake_rl/agent.py): Defines the Agent class with Q-learning logic.
- [`src/snake_rl/game.py`](src/snake_rl/game.py): Implements the Snake game environment.
- [`src/snake_rl/model.py`](src/snake_rl/model.py): Neural network model and trainer.
- [`src/snake_rl/utils.py`](src/snake_rl/utils.py): Plotting utilities.
- [`bin/train.py`](bin/train.py): Training script.
- [`bin/play.py`](bin/play.py): Play script.
- [`checkpoints/`](checkpoints/): Directory for saved models.
- [`requirements.txt`](requirements.txt): Python dependencies.
- [`LICENSE`](LICENSE): MIT License.

## License

MIT License - see [`LICENSE`](LICENSE) for details.