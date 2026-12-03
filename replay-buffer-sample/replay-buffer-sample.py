import numpy as np

def replay_buffer_sample(buffer, batch_size, seed):
    """
    Returns a deterministic sample of transitions.
    """
    rng = np.random.RandomState(seed)
    indices = rng.choice(len(buffer), size=batch_size, replace=False)
    return [buffer[i] for i in sorted(indices)]