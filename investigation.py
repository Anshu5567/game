# investigation.py


class Investigation:
    def __init__(self):
        self.clues = []
        self.evidence_log = {}

    def add_clue(self, clue_data):
        """Add discovered clue"""
        clue = {
            "id": len(self.clues),
            "type": clue_data["type"],  # photo, note, witness
            "description": clue_data["description"],
            "day_found": clue_data["day"],
            "suspect": clue_data.get("suspect", None),
            "reliability": clue_data.get("reliability", 100),
        }
        self.clues.append(clue)

    def analyze_clues(self):
        """Determine most suspicious student"""
        suspicion_scores = {}

        for clue in self.clues:
            if clue["suspect"]:
                score = clue["reliability"] / 100
                suspicion_scores[clue["suspect"]] = (
                    suspicion_scores.get(clue["suspect"], 0) + score
                )

        if suspicion_scores:
            most_suspicious = max(suspicion_scores, key=suspicion_scores.get)
            return most_suspicious, suspicion_scores[most_suspicious]

        return None, 0

    def get_clues_for_student(self, student_name):
        """Get all clues related to a student"""
        return [c for c in self.clues if c["suspect"] == student_name]


# Add to game_manager.py:
# self.investigation = Investigation()

# When player finds something:
# self.investigation.add_clue({
#     "type": "photo",
#     "description": "Photo shows Sameer near Room 47 at midnight",
#     "day": self.day_number,
#     "suspect": "Sameer",
#     "reliability": 80
# })
