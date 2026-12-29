# X Thread (no browser)

- `custom.x_thread` reads public X (Twitter) posts through two unauthenticated HTTPS endpoints, the syndication tweet result and the public status page HTML. It needs no account, no API key and no browser.

- The helper is `~/workspace/custom-connectors/custom.x_thread/bin/x_thread.py`, a Python port of the OpenCode plugin `x-thread` from `nyanshiba/harness-bonsai` (`.config/opencode/plugins/x-thread/`, commit 6e32b76, MIT). Its text digest format matches the original.

- Raw page HTML stays inside the helper. Only the assembled digest or JSON reaches the conversation.

## Connect

- There is nothing to connect. The endpoints are public and the connector descriptor sets `require_auth` to false.

- The syndication endpoint is unofficial and undocumented. X can change or retire it without notice, so treat a sudden failure as an upstream change before suspecting local setup. Since ~2026-12-18 it answers 403 unless the request carries the embed script's post-ID-derived signature params plus an `Origin: https://platform.twitter.com` header; the helper sends both (repaired 2026-12-27, following vercel/react-tweet PR #229, after other Muse users reported the same breakage). A 403 is a route failure, not evidence the post is gone; a nonexistent ID answers 400/404.

## Credentials

- This connector uses no credential. Do not ask the user for an X login, cookie or API key for it.

- Requests carry only a desktop browser user agent string. Nothing about the user is sent.

## Fetch a post or thread

- Run the helper with a status URL or a bare post ID. Thread mode is the default and builds the whole author thread.

```text
python3 ~/workspace/custom-connectors/custom.x_thread/bin/x_thread.py "https://x.com/<user>/status/<id>"
```

- Accepted inputs are `x.com` and `twitter.com` status URLs (including `www.`, `mobile.`, `m.` and `/statuses/`), `fxtwitter.com` and `vxtwitter.com` mirror URLs, `publish.twitter.com` oembed URLs that wrap a status URL, and a bare numeric post ID.

- Transport is NAT-friendly, like the original. Requests are serialized and carried on one persistent keep-alive connection per host (one for the syndication host, one for x.com), through an explicit CONNECT tunnel when a proxy is configured. Measured 2026-11-10 by counting socket connect calls for a 5-post thread fetch: 24 connections with the previous per-request urllib transport, 3 with keep-alive (the designed pair plus one re-establishment). Thread and article outputs were byte-identical before and after the change.

- The digest starts with a header line `[x-thread] @<author> / <n> posts / root=<id> / start=<id>`, then the thread body numbered in order with t.co links already expanded. Quoted posts, other authors on the start path, and replies by others follow in their own marked sections. Post lines may carry a `· fav <n>` suffix: the post's favorite count at fetch time.

- Add `--json` when a later step needs fields instead of prose. The JSON carries `posts`, `ancestors`, `replies`, `quoted`, `excluded` and a `diagnostics` object with `chain_ok`, `start_included`, `notes_completed` and `tco_remaining`; each post object carries `favorite_count` when the payload provides one.

```text
python3 ~/workspace/custom-connectors/custom.x_thread/bin/x_thread.py "https://x.com/<user>/status/<id>" --json
```

- Add `--mode post` for a single post only. It makes one syndication request, never fetches the page, and warns when the post is long form because the text may be truncated in this mode.

```text
python3 ~/workspace/custom-connectors/custom.x_thread/bin/x_thread.py "https://x.com/<user>/status/<id>" --mode post
```

- Add `--media` to also download photo attachments. Each photo is saved in its small variant under `~/workspace/x-thread-media/<post id>/` (configurable via `--media-dir` or `$X_THREAD_MEDIA_DIR`), the digest lists one `[media] photo <w>x<h> -> <path>` line per file under its post, and `--json` gives each post a `media` array whose entries carry the saved `path`, the original dimensions, the source `url` and a `medium_url` for a larger copy. The scope is the thread body, the start path and quoted posts, not replies; at most 20 files are downloaded per run, and an already-saved file is reused instead of downloaded again. A failed download degrades to a `[x-thread] notes:` line; in direct-network mode a media transport failure is exit 4, like any other direct failure. Videos and GIFs are not supported and return text only.

```text
python3 ~/workspace/custom-connectors/custom.x_thread/bin/x_thread.py "https://x.com/<user>/status/<id>" --media
```

## What the build does

- The walk goes up first, following reply parents in the syndication payload until the root, so starting from any post in a thread returns the whole thread.

- The walk then goes down. Candidate IDs are read from the newest post's page and each candidate is verified through syndication, so only the author's own self-reply chain joins the body and other people's replies land in the replies section.

- Note tweets get their full text back from the page HTML, with t.co links expanded from the page's embedded entity data.

- Article posts get their full body rebuilt from the page's embedded content blocks, in order, with headings kept. A code block in the article, such as a copy-and-paste prompt, is spliced in at the last embedded-media position when there is exactly one, and appended at the end when there are several. This article handling is an addition of this port and was not in the original plugin.

- Quoted posts are re-fetched through syndication and followed until no new quote appears.

- Set `X_THREAD_DEBUG=1` to append diagnostics to `/tmp/x-thread.log` and the rendered digest to `/tmp/x-thread-render.txt`. The paths can be changed with `X_THREAD_LOG` and `X_THREAD_RENDER`.

## Recover from errors

- Exit code 2 means the target was not a status URL or post ID. Fix the input instead of retrying.

- Exit code 3 means the start post was unavailable through syndication. The post may be deleted, protected, or the endpoint may have changed. Report that and fall back to the browser or `social.search` instead of retrying in a loop.

- An empty or short page result only disables the page-dependent parts. The thread body from syndication is still returned, so a digest with no down-chain and no note completion usually means the page fetch failed, not that the thread has no continuation. The digest flags this itself: a degraded build ends with `[x-thread] notes:` lines naming what may be missing, and `--json` carries the same signals as `diagnostics.start_page_ok` and `diagnostics.uncompleted_longform`.

- Keep request volume modest. Syndication calls run one at a time in order, and a single thread build is the intended unit of work. Do not bulk crawl timelines or poll with this helper.

## Direct-network mode (`--direct-network`)

- Opt-in only, at the user's choice. The helper ignores the environment's forward proxy, resolves names from `bin/zone.hosts` pins or DNS-over-HTTPS, and connects straight to the origin.
- Fail-closed: on failure it exits 4 and never falls back to the proxy. Exit 4 also covers a missing direct-network permission in sandboxed environments; that is the first thing to check.
- `bin/zone.hosts` is a plain-text hosts-format pin file read before any DNS lookup. Pins are taken as-is; if an address goes stale, direct mode fails closed rather than falling back. Edit it to local taste.
- Not recommended by default: the mode steps outside the network path the platform provides.

Supporting files: `bin/directnet.py` (resolution and dialing), `bin/zone.hosts` (the pins, above).

## Limits

- Replies are limited to what the public conversation page exposes without a login. Some replies stay hidden and the count in the digest is a floor, not a total.

- The down walk stops after 12 hops and the up walk after 500 posts, matching the original.

- Note completion covers the thread body only. Notes quoted by the thread, and notes in replies, stay truncated, matching the original.

- Media downloads are opt-in (`--media`) and cover photos only, in the small variant. Videos and GIFs are not supported and return text only.

- Verification: single post reads, thread builds, reply separation, quoted posts, note-tweet completion, article bodies, photo downloads and favorite counts have all been run live against real posts. The syndication signature repair (2026-12-27) is covered by offline pinned-vector tests in this repository plus a daily live smoke check.

- Deleted, protected or age-gated posts cannot be read this way.

## Related skills

- [Read X Posts and Threads](../../skills/x_post_fetch/SKILL.md)

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
