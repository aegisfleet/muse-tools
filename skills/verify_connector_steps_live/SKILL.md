# Verify connector steps against the live UI

## Check the live interface first

- Open the client yourself with `browser.browse` before you write connection or registration steps for it.

- Give the browser task the exact flow to verify and ask it to report each menu label and screen in order.

- Treat provider documentation and your memory of an earlier interface as a starting guess, not as the verified flow.

- Rewrite the steps from what the live interface shows when the live flow differs from the documentation.

## Use the user's screenshot as the source

- Read the user's screenshot before you write steps when the user shares one.

- Take the menu names, button labels and field order from the screenshot, not from documentation.

- Ask the user for a screenshot of the exact screen when you cannot reach the live interface yourself.

- Remove a disclaimer or warning that contradicts the verified flow instead of leaving both in the document.

## Write only what you verified

- Name the client and the connector in the steps, and keep the same connector name across clients when the user has settled one.

- Write each step as one action with its exact label, and leave out a step you could not verify.

- Say which steps are verified and which are still untested when part of the flow remains unchecked.

- Recheck the steps after a client update before you reuse them, because a menu can move without notice.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep the published procedure short and link the client help page for background, so a small interface change needs only a small edit.

- Record the date you last verified the flow beside the steps, so a later reader can tell whether the interface may have moved on.
