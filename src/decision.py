class DecisionMaker:
    """
    Aggregates individual claim verifications into a final judgment.
    """
    
    @staticmethod
    def aggregate(verifications: list[dict]) -> tuple[int, str]:
        contradictions = [v for v in verifications if v['status'] == 'contradiction' and v['confidence'] > 0.8]
        
        if contradictions:
            # If we found strong contradictions, the backstory is invalid (0)
            primary_conflict = contradictions[0]
            rationale = f"Contradiction detected: {primary_conflict['reasoning']}"
            return 0, rationale
        
        # If no contradictions, we assume consistency (1)
        # In a real scenario, we might check for 'consistent' signals, 
        # but the task is primarily to catch inconsistencies.
        return 1, "Backstory fits narrative constraints; no direct contradictions found."