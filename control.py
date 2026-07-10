########################################################################
# COMPONENT:
#    CONTROL
# Author:
#    Br. Helfrich, Kyle Mueller, Ryan Lyman, Emily McGovern, Raquel Miller
# Summary: 
#    This class stores the notion of Bell-LaPadula
########################################################################

# Define security levels numerically for easy comparison
PUBLIC = 0
CONFIDENTIAL = 1
PRIVILEGED = 2
SECRET = 3

# Map text string representations to security level integers
STR_TO_LEVEL = {
    "Public": PUBLIC,
    "Confidential": CONFIDENTIAL,
    "Privileged": PRIVILEGED,
    "Secret": SECRET
}

# Assign security clearances to subjects (users)
USER_LEVELS = {
    "AdmiralAbe": SECRET,
    "CaptainCharlie": PRIVILEGED,
    "SeamanSam": CONFIDENTIAL,
    "SeamanSue": CONFIDENTIAL,
    "SeamanSly": PUBLIC
}

def get_level_names():
    """Returns a list of valid level strings for prompting the user."""
    return ["Public", "Confidential", "Privileged", "Secret"]

def is_valid_level(level_str):
    """Checks if the user typed a valid level name."""
    return level_str in STR_TO_LEVEL

def get_user_level(username):
    """Get the security clearance level of a user."""
    return USER_LEVELS.get(username, PUBLIC)

def get_level_from_str(level_str):
    """Convert a text control level string to its integer level."""
    return STR_TO_LEVEL.get(level_str, PUBLIC)

def can_read(subject_level, object_level):
    """Simple Security Property: No Read Up (Subject >= Object)"""
    return subject_level >= object_level

def can_write(subject_level, object_level):
    """Star Property: No Write Down (Subject <= Object)"""
    return subject_level <= object_level