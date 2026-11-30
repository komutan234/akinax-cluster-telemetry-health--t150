"""Decide the best programming language and file extension yourself based on the task.
Return ONLY a single valid JSON object with keys:
  "language": string (e.g. "HTML/CSS/JS", "C#", "C++", "Python", "PHP", etc.),
  "filename": string (appro"""

SOFT_TEMP_LIMIT_C = 60.0
HARD_TEMP_LIMIT_C = 66.0

def evaluate_thermal_state(temp_c: float) -> str:
    if temp_c >= HARD_TEMP_LIMIT_C:
        return 'HALT_COOLING'
    if temp_c >= SOFT_TEMP_LIMIT_C:
        return 'THROTTLE_SOFT'
    return 'NORMAL'
