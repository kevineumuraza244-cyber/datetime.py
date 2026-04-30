from datetime import datetime
from dateutil import parser
import arrow
import pendulum


def get_meeting_time():
    user_input = input("Enter meeting time (e.g. 'tomorrow 5pm', 'April 30 2026 14:00'): ")
    
    # dateutil parses natural language
    dt = parser.parse(user_input)
    return dt


def display_formats(dt):
    print("\n--- BASIC DATETIME (datetime) ---")
    print(dt)

    print("\n--- ARROW FORMATS ---")
    a = arrow.get(dt)
    print("ISO:", a.isoformat())
    print("Human:", a.humanize())

    print("\n--- PENDULUM TIMEZONE (Kigali → UTC) ---")
    p = pendulum.instance(dt, tz="Africa/Kigali")
    print("Kigali Time:", p)

    print("UTC Time:", p.in_timezone("UTC"))


def reminder_info(dt):
    now = datetime.now()
    diff = dt - now

    print("\n--- REMINDER INFO ---")
    print("Time remaining:", diff)


def main():
    print("📅 Smart Meeting Scheduler\n")

    meeting_time = get_meeting_time()
    
    display_formats(meeting_time)
    reminder_info(meeting_time)


if __name__ == "__main__":
    main()