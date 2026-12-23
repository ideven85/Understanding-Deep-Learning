import numpy as np

def calculate_return(rewards, gamma,t=0):

    if len(rewards)==0 :
        return 0
    if t==len(rewards)-1:
        return rewards[t]

    return rewards[t]+gamma*calculate_return(rewards,gamma,t+1)

def mc_q_estimation(episodes: list, n_states: int, n_actions: int, gamma: float, method: str = "first_visit") -> list:
    """
    Estimate action-value function Q(s, a) from episodes using Monte Carlo methods.

    Args:
        episodes: List of episodes, each episode is a list of (state, action, reward) tuples.
        n_states: Number of states.
        n_actions: Number of actions.
        gamma: Discount factor.
        method: "first_visit" or "every_visit".

    Returns:
        Nested list of shape (n_states, n_actions) with Q-values rounded to 4 decimal places.
    """
    episodes = np.array(episodes)
    states = episodes[:,:,0]
    actions = episodes[:,:,1]
    rewards = episodes[:,:,2]
    q_value = np.zeros((n_states,n_actions))

    returns = calculate_return(rewards, gamma, n_states)

    for state in range(n_states):

        for action in range(n_actions):









episodes = [[(0, 0, 1.0), (1, 0, 2.0), (0, 0, 3.0)]]
n_states=2
n_actions=2
gamma=0.9;
method='first_visit'