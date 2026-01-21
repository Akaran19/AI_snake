# AI Snake Game

This project implements an AI-powered Snake game using reinforcement learning (Q-learning) with a neural network. The agent learns to navigate the snake to eat food while avoiding collisions, utilizing techniques like target networks and prioritized experience replay.

## Features

- **Reinforcement Learning**: Q-learning with a neural network ([`Linear_QNet`](model.py)) to train the agent.
- **Game Environment**: Custom Snake game ([`SnakeGameAI`](game.py)) with rewards for approaching food and penalties for loops.
- **Training**: Experience replay and target network updates for stable learning ([`QTrainer`](model.py)).
- **Visualization**: Plot training progress ([`plot`](helper.py)).
- **Headless Training**: Supports training without display for efficiency.

## Installation

1. Clone or download the project.
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

## Usage

- **Train the AI**: Run `python main.py` or `python train.py` to start training. The model saves periodically to `model/model.pth`.
- **Play the Game**: Modify [`SnakeGameAI`](game.py) to enable display (`display=True`) for visualization.
- **View Results**: Training plots are saved as `plot_*.png`.

## Files Overview

- [`agent.py`](agent.py): Defines the Agent class with Q-learning logic.
- [`game.py`](game.py): Implements the Snake game environment.
- [`model.py`](model.py): Neural network model and trainer.
- [`train.py`](train.py): Training loop.
- [`helper.py`](helper.py): Plotting utilities.
- [`main.py`](main.py): Entry point.
- [`requirements.txt`](requirements.txt): Python dependencies.
- [`LICENSE`](LICENSE): MIT License.

## License

MIT License - see [`LICENSE`](LICENSE) for details.