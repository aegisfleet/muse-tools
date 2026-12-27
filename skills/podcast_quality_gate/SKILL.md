# Podcast Quality Gate

## Check the raw audio before mixing

- Run silence detection on every raw voice track before mixing in music.

- Flag any raw silence longer than 1.5 seconds at minus 40 decibels for review.

- Reject a silence result taken from the finished mix because background music can fill silent gaps.

- Hold delivery when raw silence remains unexplained.

## Check repeats and script alignment

- Transcribe the generated audio and compare the transcription with the script.

- Flag repeated phrases in the transcription even when a spectral similarity check returns clean.

- Compare the spoken duration with the script length and investigate a large mismatch before delivery.

- Hold delivery when the transcription or the duration check disagrees with the script.

## Check the final mix spec before delivery

- Check the final mix audio spec before delivery with a tool that reports sample rate, channels and bitrate.

- Compare the reported spec with the series expected spec and hold delivery when it differs.

- When a series has a fixed delivery spec (for example 48kHz stereo at 192kbps), hold delivery when the mix reports anything else, such as mono, 24kHz or a lower bitrate.

- Remix or regenerate the mix from passed audio when the spec differs and recheck the new file before delivery.

- Never deliver a mix at the wrong spec and fix it after delivery.

## Repair a broken tail

- Regenerate a broken segment at most twice.

- Replace a repeatedly broken tail with an editorial ending that uses healthy audio already generated.

- Drop only material that the episode already covered earlier when shortening the ending.

- Close the episode with healthy audio and a complete greeting instead of keeping a broken tail.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Spot check the closing minute of the final mix before delivery because tail defects can survive earlier checks.
