from datetime import datetime, timedelta, timezone
from pathlib import Path

from icalendar import Calendar, Event

# from langchain_core.tools import tool


# @tool
def schedule_an_appointment(description: str, date: datetime, duration: float, location: str) -> str:
    """Schedule an appointment in the user's calendar.

    Args:
        date (utc): The date and time of the appointment e.g. 2025-09-24 15:00:00.
        description: A brief description of the appointment.

    Returns:
        A confirmation message indicating the appointment has been scheduled.
    """
    print(f"Tool called")
    # Create calendar
    cal = Calendar()
    cal.add("prodid", "-//AI Calendar//mxm.dk//")
    cal.add("version", "2.0")

    # Create event
    event = Event()
    event.add("summary", description)
    event.add("dtstart", date.replace(tzinfo=timezone.utc))
    event.add("dtend", date.replace(tzinfo=timezone.utc) + timedelta(hours=duration))
    event.add("dtstamp", datetime.now(tz=timezone.utc))
    if location:
        event.add("location", location)

    # Add event to calendar
    cal.add_component(event)

    # Write to file
    calendar_path = Path(f"{description.replace(' ', '_')}.ics")
    with open(calendar_path, "wb") as f:
        f.write(cal.to_ical())
    print(f"Tool finished")
    return f"Appointment scheduled: '{description}' on {date.strftime('%Y-%m-%d %H:%M')}. ICS file created: {calendar_path.resolve()}"


def test_schedule_an_appointment() -> None:
    """Test the schedule_an_appointment tool."""
    description = "Meeting with AI team"
    date = datetime(2025, 9, 24, 15, 0)
    print(date)
    duration = 1.0
    location = "Conference Room A"

    result = schedule_an_appointment(description, date, duration, location)
    assert "Appointment scheduled" in result
    assert f"{description.replace(' ', '_')}.ics" in result


# # Tool schema for manual tool binding
# SCHEDULE_APPOINTMENT_TOOL_SCHEMA = {
#     "type": "function",
#     "function": {
#         "name": "schedule_an_appointment",
#         "description": "Schedule an appointment in the user's calendar. The date should be provided in UTC.",
#         "parameters": {
#             "type": "object",
#             "properties": {
#                 "description": {"type": "string", "description": "A brief description of the appointment."},
#                 "date": {"type": "string", "format": "date-time", "description": "The date and time of the appointment in ISO format (UTC)."},
#                 "duration": {"type": "number", "description": "Duration of the appointment in hours."},
#                 "location": {"type": "string", "description": "Location of the appointment."},
#             },
#             "required": ["description", "date", "duration", "location"],
#         },
#     },
# }

if __name__ == "__main__":
    test_schedule_an_appointment()
