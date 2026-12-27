# Rendered Media Quality Gate

## Inspect the final render itself

- Run this gate on the exact rendered file that will be published, especially when scheduled or delegated work publishes without the user seeing the finished media first.

- Treat a healthy source clip, a correct looking script and a successful render command as no proof about the final file, because frame extraction, layout, generation and spoken narration defects can hide in the script or appear only in the rendered output.

- Extract frames from every scene of the final render, including the opening hook, and look at those frames before publishing.

## Check motion in the source clip and the rendered file

- Measure stillness in each source clip over the exact window that will be displayed before the first render, because a generated clip can stop moving before its displayed segment ends.

- Trim, speed up, regenerate or fall back to a still visual when the source clip itself is still inside that window, since re-rendering cannot restore motion the source never had.

- Measure consecutive duplicate frames inside segments that are meant to move and compare the effective frame rate with the source clip.

- Treat repeated freeze and jump runs in a moving segment as a failed gate, even when the source clip plays smoothly on its own.

- Diagnose before repeating a fix when duplicate runs recur at the same timestamps after a re-render, because identical failures point at the source clip rather than the render.

- Fix a render-side motion failure before publishing by normalizing the embedded clip frame rate and keyframe interval ahead of rendering, then re-render and measure the new file again.

- Name intentional still segments in the check so a held card or a static illustration is not mistaken for a frame rate failure.

## Check text in the rendered frames

- Read every caption, headline and emphasized phrase in the extracted frames at the final size and check for overlap, clipping and crowding against the following text.

- Check the longest line and the largest emphasis treatment, not only a typical line, because emphasis that scales text visually may not reserve layout width for it.

- Re-render after any template or emphasis change and inspect the same frame again before the change reaches a published post.

## Check the cover at listing size

- Inspect the cover or thumbnail at the size and crop the platform grid or list actually shows, with platform overlays such as view counts in place, not only as a full size frame.

- Confirm the subject or its category is identifiable without opening the post, because a cover that reads well full size can become only a mascot, a score or a colour block in the grid.

- Put the subject name and category in large type on the cover when no subject image can be shown, and use a generic category pictogram rather than a likeness when rights or accuracy rule out the real image.

- Keep identifying text clear of the overlay zone and re-check the reduced cover beside neighbouring posts before publishing a new cover format.

## Audit generated visuals against the source facts

- Write the element list, real dimensions, structure and actual moving parts from the source facts before generating an illustration or a motion clip of a real product or place.

- Constrain the generation prompt with that list and with what must not be added, such as extra rooms, fixtures, decoration, glow, self movement or a larger scale than the real item.

- Compare the generated visual element by element with the list before publishing and regenerate when it adds elements, scale or movement the real item does not have.

- Prefer a plainer visual that understates the item over a richer one that overclaims it, and put the real dimensions in the copy when the item is small enough for scale to mislead.

- Check the rights terms before using a source product image as a generation base, and use structural facts from the source data instead when those terms do not allow it.

## Audit spoken claims against the source facts

- Compare each narration claim with the source wording it compresses, especially minus and caution lines, before synthesis.

- Keep the scope qualifier the source carries, such as the audience, mode, accessory or named standard the limitation applies to, because dropping it turns a narrow limitation into a general weakness.

- Keep a countervailing supported feature or mitigation in the same line when omitting it would reverse the impression, and name the specific unsupported item instead of the whole category.

- Rewrite or drop a claim that cannot keep its qualifier at the script length, rather than publishing the broader version.

## Check the spoken narration reading

- Scan the text to speech script before synthesis for words whose reading splits by context, such as verb forms and counters, and write those words in kana in the speech text while keeping the display captions in their normal written form.

- Keep a running list of readings that have already been misread once and apply the kana form to every later script, because a word list fixed in one pipeline record does not reach the next format.

- Verify the narration in the final rendered file against the script, not only the script text, since a correct looking script can still be spoken with the wrong reading.

- Treat a transcript normalized back to kanji as no proof of the reading, and compare a kana or phonetic transcript when one is available for the words on the misread list.

- Re-synthesize the affected line with the kana form and re-render when the spoken reading differs from the intended one, rather than publishing and relying on a listener to catch it.

## Hold publication on a failed gate

- Hold the post when any part of this gate fails and re-render or regenerate, rather than publishing first and fixing after the user spots the defect.

- Treat a retry or re-render cap in a job instruction as a stop for diagnosis, never as a pass, and surface a still failing gate as a decision before publishing instead of a footnote in the report after it.

- Report the gate result with the measured values, such as the longest duplicate frame run in moving segments, any still interval in the source clip, the frames inspected, the grid size cover check, the narration claim audit and the narration reading check, instead of only stating that the media was checked.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Show the user one extracted frame from the final render when a visual claim is borderline, because their eye settles scale and overlap questions that measurements leave open.

- Play the user the narration line from the final render when a reading is borderline and no phonetic transcript settles it, because their ear catches a misreading that a kanji transcript hides.
