# Verify a deployed change on every surface before claiming a fix

## Rebuild and bust the cache

- Rebuild the site after every fix and confirm the build completed before you open the result.

- Open the live rendered page in a fresh browser session with cache disabled or with a fingerprinted asset URL so stale CSS or JavaScript cannot hide the change.

- Repeat the check in a second fresh load when the first load looks unchanged because a cached asset can survive one reload.

- Test desktop and mobile viewports separately because a fix in one layout can leave the other broken.

## Measure the exact spot

- Identify the exact element the user or the report points to by selector and visible text before you measure anything.

- Read the computed margin, padding, position and width for that element instead of judging alignment by eye.

- Take a screenshot at the same viewport and scroll position before and after the fix and compare the same element in both images.

- State the measured values in your report and name the element you measured so the user can check the same spot.

- When the user sends an annotated screenshot that contradicts your claim, admit the miss, find the element in their annotation and remeasure that element before you answer.

## Cover every surface the user will look at

- List every section of the page where a new or changed field conventionally belongs before you implement it, including summary areas and detail tables, because the user may expect it in more than the first spot you chose.

- Check each listed surface in the live render and add the field to each one the request covers, or name the surface you deliberately left unchanged and why.

- Send a screenshot that shows where the change landed with the delivery report, instead of only stating that the display was confirmed, so the user does not have to ask where it is.

- When the user names another surface from their own screenshot, treat that surface as part of the original request, add the field there, and re-verify both surfaces for duplicate or inconsistent display.

## Establish visual order from every occurrence

- Search the rendered page for every occurrence of each named section or field, including hero and summary cards and repeated summary blocks, before you state its order, presence or absence.

- Determine the order from the rendered visual position of those occurrences at a stated viewport, not from DOM order, a heading list or the first match alone, because a repeated block can sit far from the copy you found first.

- Name which occurrence a traversal or claim uses when the same heading appears more than once, and check whether an earlier occurrence already satisfies the proposed order before you say the order is impossible or the site must change.

- Say the visual order is unverified when you could not measure the rendered positions, instead of presenting DOM or summary block order as the displayed order.

## Cover every API and MCP surface that returns the same entity

- List every tool, endpoint and serializer that returns the same entity before you implement a new or changed field, including list, detail, compact, deals and comparison variants, because one surface can pass upstream data through while the others normalize it.

- Call the live deployed version with the same entity ID on each listed surface and diff the responses for field presence, value, timestamp format, timezone and precision, and label wording and date formatting.

- Check the asymmetric classes the field touches, such as investigated and uninvestigated, in stock and no listing, and changed and unchanged values, and name any class where the field is deliberately absent and why.

- Check the zero and no-change case in labels and percentages before delivery, because a correct value can still render as a misleading signed zero or a padded date.

- Update the server instructions, tool descriptions and any display note in the same change, stating which field is primary, when a secondary field is shown, and how similarly named fields differ, then read the deployed instructions back instead of trusting the local copy.

## Check the built artifact

- Grep the built HTML for internal links and confirm each one starts with the site subpath when the site is served under a subpath.

- Confirm a page returning 200 does not prove its links work because a broken link can sit on a live page.

- Confirm the deployed file matches the local build by checking the deployed asset hash or fingerprint when a fix is visible locally but not live.

- Hold the claim that a fix is done until every check for the surfaces the change touches agrees, including the fresh live render and measured values for page surfaces, a visual order list covering every occurrence of each named section when order is claimed, a clean same-entity cross-surface diff for API and MCP surfaces with any remaining difference named in your report as deliberate, the built artifact check, and an inspected screenshot of every slide or page of a deck or Space with any unverified slide named.

## Verify at the site's own breakpoints

- Read the CSS breakpoints for the site before you choose verification widths and record each breakpoint value in your plan.

- State the exact viewport width you rendered for every claim and name the breakpoint band that width belongs to.

- Test each band between breakpoints separately because a rule gated above one breakpoint can leave the band below it unchanged.

- Never report a width band as verified when your browser could not render that width and name the unverified band in your report instead.

- When the user reports a fix is missing at their window width, get that width from the user or their screenshot and remeasure at that exact width before you answer.

- Compare the user reported width with the CSS breakpoint and the media query for the rule before you claim the fix is deployed.

## Inspect every slide or page of a deck or Space yourself

- Look at a screenshot of every slide or page at the size it will be presented or read at before delivery, especially the densest slide and the bottom edge where banners, captions and footers compete for the same space.

- Treat a builder verification note or audit pass as its own test, not as your inspection, and do not relay a no overlap or no clipping claim for slides you have not seen rendered.

- Name any slide or page you could not get a definitive image of as unverified in the delivery, instead of letting a partial check read as a whole deck check.

- Check the deck with the fonts and viewport the reader will actually get when the audit environment could not load them, because a fallback font can hide the overlap the real font creates.

- Decode a QR code from the final rendered slide at presentation size, or say that decode is unverified, because a correct payload in the source markup does not prove the rendered code scans.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for an annotated screenshot when a visual report is ambiguous because their annotation names the exact element to measure.

- Reopen the page in a fresh private window when a normal reload still shows the old layout because that isolates the cache from the code.
