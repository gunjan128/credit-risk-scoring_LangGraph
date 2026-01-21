from uuid import uuid4
from copy import deepcopy
from datetime import datetime
from schemas.state_schema import AgentState

class StateManager:
    def __init__(self):
        self.state = AgentState()
        self.history = []  # for audit trail

    def get_state(self):
        return deepcopy(self.state)

    def update_state(self, section: str, data):
        """
        Update only specific sections of the state to prevent overwriting.
        """
        if section not in ['documents', 'features', 'risk_scores', 'compliance', 'recommendations']:
            raise ValueError(f"Invalid state section: {section}")

        # Save current state to history
        self.history.append(deepcopy(self.state))

        # Append new data
        current_list = getattr(self.state, section)
        current_list.append(data)
        setattr(self.state, section, current_list)

        # Update version & timestamp
        self.state.version = str(uuid4())
        self.state.updated_at = datetime.utcnow()

        # Return the updated AgentState
        return deepcopy(self.state)

    def get_history(self):
        return deepcopy(self.history)