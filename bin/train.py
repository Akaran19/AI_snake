import torch
import torch.nn as nn
import torch.optim as optim
import random
import numpy as np
from collections import deque
import matplotlib.pyplot as plt
from IPython import display
import heapq
import pygame
import random as rand
from enum import Enum
from collections import namedtuple

plt.ion()

MAX_MEMORY = 100_000
BATCH_SIZE = 1000
LR = 0.001

from src.snake_rl.model import Linear_QNet, QTrainer
from src.snake_rl.game import SnakeGameAI, Direction, Point
from src.snake_rl.agent import Agent
from src.snake_rl.utils import plot
def train():
    plot_scores = []
    plot_mean_scores = []
    total_score = 0
    record = 0
    agent = Agent()
    game = SnakeGameAI(display=False)
    while True:
        state_old = agent.get_state(game)
        final_move = agent.get_action(state_old)
        reward, done, score = game.play_step(final_move)
        state_new = agent.get_state(game)
        agent.remember(state_old, final_move, reward, state_new, done)
        agent.train_short_memory(state_old, final_move, reward, state_new, done)

        if done:
            game.reset()
            agent.n_games += 1
            agent.train_long_memory()

            if score > record:
                record = score
                agent.model.save()
            if agent.n_games % 100 == 0:
                agent.model.save(f'model_checkpoint_{agent.n_games}.pth')
            
            print('Game', agent.n_games, 'Score', score, 'Record:', record)

            plot_scores.append(score)
            total_score += score
            mean_score = total_score / agent.n_games
            plot_mean_scores.append(mean_score)
            plot(plot_scores, plot_mean_scores)

if __name__ == '__main__':
    train()