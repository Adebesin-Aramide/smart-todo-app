import re

# Pattern for detecting tags (e.g., @work)
TAG_PATTERN = re.compile(
    r"@\w+"
)

# Pattern for extracting due dates in YYYY-MM-DD format
DATE_YYYY_MM_DD_PATTERN = re.compile(
    r"due:\d{4}-\d{2}-\d{2}"
)

# Simple priority pattern (e.g., #high, #low)
PRIORITY_PATTERN = re.compile(
    r"#(high|medium|low)"
)

# Pattern for simple email detection
EMAIL_PATTERN = re.compile(
    r"assigned:\S+@\S+\.\S+"
)

# Basic pattern for times (e.g., at 3pm)
TIME_PATTERN = re.compile(
    r"(at|by)\s\d{1,2}(am|pm|AM|PM)"
)
