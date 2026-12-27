# Audit a scheduled job for duties it cannot carry out

## Cross-check every duty against its fences

- List each required action in the job body before you create or update a scheduled task, including actions that only trigger past a threshold, on a date, or when a check finds a problem.

- Check each action against the fences that will bind the run, such as a prohibition on editing a named file, another upkeep job owning that file, a read-only scope, or an approval the run cannot obtain.

- Treat a duty the run is fenced out of as a design defect, not as work the worker will somehow complete. A conditional duty fails exactly on the day its condition first holds.

- Resolve the conflict in the body itself. Move the action to the job or session that owns it, reduce this job to measuring and reporting the condition, or obtain the missing permission before scheduling.

- State in the body whether meeting the condition is a completion requirement or a report-only finding, so a healthy run is not marked incomplete for a step it was never allowed to take.

## Handle a repeated incomplete run

- Compare a failed or incomplete run with the previous run of the same job before you let it ride the schedule again.

- Name the exact conflict when the same unfinished step repeats, quoting the duty and the fence that blocks it rather than reporting a generic failure.

- Bring the user one concrete repair when the fix changes the job body or its scope, showing what the revised duty would be and what would stop being attempted.

- Keep the rest of the job running on its schedule while that decision waits, and do not widen the job scope on your own to work around the fence.

- Verify the repair on the next run by the step that previously stayed unfinished, not by the job merely starting or finishing without an error.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a job whose parts answer to different owners into a measuring job that reports and an owning job that acts, when one body keeps collecting duties its run cannot perform.

- Prefer a script-first check that wakes an agent only on the threshold crossing when the condition is mechanical, so the conflict surfaces once instead of failing on every run.
