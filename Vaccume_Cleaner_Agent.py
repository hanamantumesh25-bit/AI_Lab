class SimpleReflexVacuumAgent:
    """An AI reflex agent that chooses actions based solely on current percepts."""
    def __init__(self):
        pass

    def program(self, location, status):
        # Rule 1: If the current square is dirty, clean it.
        if status == "Dirty":
            return "Suck"
        # Rule 2: If clean and in room A, move right.
        elif location == "A":
            return "Right"
        # Rule 3: If clean and in room B, move left.
        elif location == "B":
            return "Left"


class VacuumEnvironment:
    """The two-room simulation environment."""
    def __init__(self):
        # Initial environment state: both rooms start dirty
        self.status = {"A": "Dirty", "B": "Dirty"}
        self.agent_location = "A"  # Agent starts in Room A

    def step(self, action):
        """Updates the environment state based on the agent's action."""
        if action == "Suck":
            self.status[self.agent_location] = "Clean"
        elif action == "Right":
            self.agent_location = "B"
        elif action == "Left":
            self.agent_location = "A"


# --- Simulation Execution ---
env = VacuumEnvironment()
agent = SimpleReflexVacuumAgent()

print("Initial State:", env.status)
print(f"Agent starts at Location: {env.agent_location}\n")

# Run the simulation for 4 environment steps
for step in range(1, 5):
    current_loc = env.agent_location
    current_status = env.status[current_loc]
    
    # Agent perceives the current state and decides on an action
    action = agent.program(current_loc, current_status)
    
    print(f"[Step {step}] Percept: ({current_loc}, {current_status}) -> Action: {action}")
    
    # Environment reacts to the action
    env.step(action)

print("\nFinal State:", env.status)
