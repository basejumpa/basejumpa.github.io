# Blocked infusion line

If the line is blocked, the patient receives no medication, and nobody in the room can see it. ^RISK-001

## Alarm on a blocked line ^REQ-001

The pump shall raise an audible alarm within 10 seconds after the line is blocked.

Mitigates RISK-001.

Ten seconds is a compromise. A shorter limit would trigger false alarms whenever the patient moves an arm, and staff learn to ignore an alarm that is usually wrong.

## Test with a clamped line ^TC-001

Verifies REQ-001.

Clamp the line during a running infusion and measure the time until the alarm sounds.
