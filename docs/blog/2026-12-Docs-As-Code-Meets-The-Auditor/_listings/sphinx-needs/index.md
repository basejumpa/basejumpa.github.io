# Blocked infusion line

```{risk} Unnoticed interruption
:id: RISK-001

If the line is blocked, the patient receives no medication, and nobody in the room can see it.
```

```{req} Alarm on a blocked line
:id: REQ-001
:mitigates: RISK-001

The pump shall raise an audible alarm within 10 seconds after the line is blocked.

Ten seconds is a compromise. A shorter limit would trigger false alarms whenever the patient moves an arm, and staff learn to ignore an alarm that is usually wrong.
```

```{test} Test with a clamped line
:id: TC-001
:verifies: REQ-001

Clamp the line during a running infusion and measure the time until the alarm sounds.
```
