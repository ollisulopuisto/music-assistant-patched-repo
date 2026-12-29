# Changelog

What each published version of the **Music Assistant+** add-on changed, for whoever
promotes it. Versions follow the add-on's own scheme, `<upstream>-upnext.<build>`.
The add-on's per-release patch list and upstream notes are in
[`music-assistant-upnext-test/CHANGELOG.md`](music-assistant-upnext-test/CHANGELOG.md),
which the build writes.

## [Unreleased]

- Spotify Soloist gives up on a silent track after 17 s instead of 30 s (server 0010). The stream's own limit is 20 s and always came first, so the log only said "Source stalled". It now says "Spotify stopped sending audio". This does not cure a stall, it names it. The test that was left out of the build for this now runs. Not tried on a device.

- An audit of every patch, fixing what it found. Each fix has a test that failed first; nothing here was tried on a device.
  - Sleep timer (server 0014, frontend 0010): "end of the album" and "finish within" are timed anew. Skipping, seeking, another speed, a pause or an announcement moves the stop with the music; a crossfade that ends the last track early still stops there; an album counts as one album when only some of its tracks are matched to the library. "End of the track" and "end of the chapter" are upstream's own. "Until the end of the album" is offered only for a track that has one. Server 0018, a test of the old code, is dropped.
  - Spotify Soloist (server 0010): 5 seconds without audio from the capture ended the track. This patch only meant to log the silence, but its check raised an error of its own. It may explain some of the stalls; the logs of a stall would tell.
  - Stereo from a surround file that is buffered as float (server 0122) came out about 7.7 dB too loud and clipped. A squeezelite player set to one channel was announced as having as many as the source (server 0120).
  - Now-playing dashboard: the stream format and the artist image never reached it (server 0011). Idle close stopped music that the Cast device played by itself, and a device that did not answer in time kept its dashboard session (server 0013 and 0017).
  - Pocket Casts: Up Next is read from the account on every visit, where the listing cache had shown an older queue, and it opens in queue order (server 0001, frontend 0015). An episode without show notes no longer breaks its folder (server 0003).
  - Discover rows: rows of Spotify, Deezer and others vanished when they shared a translation key with another service's row, so "Recently played on Spotify" was gone (server 0005). `dedupe` in `recommendations_layout.json` is now off unless switched on, and drops only what the library offers itself.
  - Jump strips (frontend 0006, 0009, 0014): the numbered strip stays in view while scrolling, a jump lands on the row below it, and it no longer lies over the Close and Settings buttons. The A-Z strip also shows on lists sorted by artist or album name.
  - Show notes (frontend 0001 and 0002): `class` and `style` in a feed's HTML are removed, so an episode cannot lay itself over the app. Numbered episodes show their notes too, and the fullscreen notes start from the top for each episode.
  - The settings texts of server 0013 and 0120 are where upstream's checks and translations expect them.
- The sidplayfp build checks the two emulator sources against the commits they were pinned at (server 0131).
- Publish build: only the jobs that publish can write to the repository, the packages or the issues; the tests and the frontend build run with a read-only token. Third-party actions are pinned to a commit. The build cache is gone: the tests run third-party packages that could have written to it, and storing it took 2.5 to 8 minutes to save about 2.
  - The pull request check and the publish build find the upstream version with the same script and run the same tests (`scripts/upstream.py`, `test-patches.yml`), so a new upstream release cannot pass in one and fail in the other. The tests cover every test file the patches touch, not a list kept by hand.
  - Building an older or a beta release by hand continues that release's own numbering instead of reusing a published version, and a branch name is refused.
  - A successful build closes only its own failure issue. The add-on's changelog shows wrapped patch titles whole.
- Documentation: the README lists every patch and a test keeps it so; home network addresses and local paths are replaced by placeholders (they remain in the git history).

- HVSC tunes start playing while they are being rendered (server 0130). The whole tune used to be rendered into a temporary file first, and in the add-on that file lives in memory: a 3-minute tune took over 3 s and 32 MB, a 10-minute one 10 s and 106 MB, on a machine faster than most Home Assistant hosts. The first audio of a 3-minute tune now comes after 0.1 s, nothing is written, and stopping ends the emulator at once. Measured with the real sidplayfp through FFmpeg; not tried on a device.
  - Seeking works. The emulator has to play up to the asked point first, at about 50 times playback speed here.
  - A download from the HVSC mirror is capped at 1 MB, times out after 30 s and must be a SID file. An emulator that fails now reports its own message.
  - Removed: the unused SID header and song length parsers, the promise of similar tracks (never implemented, so asking for them raised an error), five composers and 16 letters that opened as empty folders.
  - The provider has its first tests, 16 of them, and the publish build runs them.

- Upstream 2.11.2 (frontend 2.17.405.post2): frontend `0002-show-notes.patch` re-based, two hunks had moved context; no behaviour change. All other server and frontend patches apply as they were. The pull request check now tests against 2.11.2 as well; it still used 2.11.1, so it passed while the publish build failed.

- Paging a long podcast no longer rebuilds all its episodes for every page (server 0128, on top of 0127). Measured over 20 pages: 1000 episodes 0.99 s to 0.17 s, 3000 episodes 3.15 s to 0.53 s; no real difference for short podcasts, and the memory peak drops only a little. Listening progress is filled in on copies, so it never sticks to the shared list. Not tried on a device.

- Paging a long playlist no longer rebuilds the whole playlist for every page (server 0127). Upstream's listing cache is on disk, so each page of 50 read, parsed and rebuilt all items, and the letter strip did it once more beside the first page. The last listing is now kept in memory for a minute (about 18 MB for 5000 tracks). Measured with 5000 tracks, 40 pages plus the letter strip: 11.4 s to 1.1 s of CPU, memory peak +160 to +88 MB, longest server stall 130-160 to 60 ms. Not tried on a device.
- Dropped server 0125 (a provider's new cover replaces its old one): upstream 2.11.1 does this itself, and our patch had started to put the server's cover behind other artwork, failing upstream's own `test_album_with_new_id_shows_the_new_cover`.

- Surround PCM buffers now follow the host's buffer preset (server 0126): 64, 128 or 256 MiB, the budget upstream already sets for DSD. They had a flat 256 MiB cap whatever the host, held once for the playing track and again for the preloaded next one. A 96 kHz/24-bit 5.1 buffer drops from 99 to 64 MiB on the smallest preset and from 256 to 128 MiB on the middle one; a 44.1 kHz DTS-CD already fitted the smallest (about 61 MiB). Stereo is unchanged. Found while tracing the add-on being OOM-killed on a 3.3 GB host during 5.1 playback; it lowers the peak but is not shown to be the cause. Not tried on a device.

- Upstream 2.10.7: `0011-now-playing-details.patch` re-based on `music_assistant/controllers/player_queues/controller.py` where upstream refactored media item handling into `if media_item := queue_item.media_item:` and added podcast/album handling; all server and frontend patches apply cleanly.
- Build workflow: automatically comment on and close any open `build-failure` issue when the publish job succeeds, and set `FORCE_JAVASCRIPT_ACTIONS_TO_NODE24: "true"` across workflows.

Upstream 2.10.6 (9.10.2026): `0122-preserve-dsd-stereo-downmix.patch` re-based, its `test_ffmpeg.py` hunk no longer applied; all 14 server and 4 frontend patches apply and the affected tests pass on 2.10.6.

Waiting for the next publish build (patches are committed, not pushed):

- Rebased for upstream 2.10.8 (23.10.2026), which the next build picks up as the newest stable: `0120`, `0122` and `0124` conflicted with the new `pcm_container_bit_depth` in the PCM buffer format and in audio analysis (2.10.8 sizes a buffer of an odd source depth by its 32-bit container; surround DSD still stays float PCM, other DSD 24-bit). The frontend pin moved to 2.17.297.post1; all frontend patches apply there. Also `0110` kept `_DEFAULT_LOCAL_FILE` (it had renamed it, which broke upstream's own `test_default_local_file`). On 2.10.8 with the patches 8 tests fail in this environment: 6 also fail on pristine 2.10.8 (`test_filtergraph_complex_runs_in_ffmpeg`, 4 in `test_shared_playback`, `test_write_replaygain_track_gain_read_only`) and 2 are the `test_audio_analysis` mock-buffer tests noted above.

- An album from a media server (Navidrome) showed a blank cover after the server's library was rescanned. The rescan gave the album a new id, the library item matched by name kept the old cover id next to the new one (images were merged into one list), and the dead old id came first: the server answered "not found" for every size that was not already cached (the 80 px thumbnail still showed, from the image cache). A provider's new artwork now replaces the artwork it gave before; other providers' artwork is kept (server 0125). The stored list is corrected the next time the provider's albums are synced; a queue built before the rescan keeps the old ids until it is cleared and filled again. Not tried against a live Navidrome.

- Multichannel changes (0120) broke 19 upstream stream tests on 2.10.7: `arriving_audio_format` assumed every stream record has `decoded_audio_format`, and a record that is not a full `StreamDetails` raised `AttributeError` in the flow format and restart checks. It now falls back to the claimed format (server 0124). Two `test_audio_analysis` tests still fail with 0120 (they hand the analysis worker a mock buffer whose `pcm_format` cannot be compared); `test_filtergraph_complex_runs_in_ffmpeg` fails without our patches too (the local FFmpeg lacks `afir irnorm`).

- Performance pass over our own patches (server 0015-0017, frontend 0011-0013); upstream code untouched:
  - A big playlist is read once per visit instead of once per 50-item page. For 5000 Spotify tracks each page cost about 0.2 s of server event loop plus a database read per provider page, so scrolling to the end cost about 16 s; the count sent with the first page read it once more, and a refresh fetched the playlist from Spotify twice. Items are now kept in memory for 90 s (two playlists at most), overlapping requests share one read, sorted views are built once, and editing a playlist clears what was kept.
  - Sleep timer: paused near a track end, a boundary timer re-armed itself about twice a second and sent a player update to every client each time. Paused, it now checks back every 5 s quietly; stopped playback ends it. The queue is read only as far as the mode needs.
  - Now-playing dashboard: idle close now watches the player the dashboard shows. A dashboard showing a group or another speaker was timed against the Cast device's own (idle) playback and would have closed mid-music. With idle close at 0 the dashboards no longer follow player updates.
  - Now-playing dashboard: without an artist portrait the cover was loaded twice and drawn over itself; the 60 fps lyrics clock ran for every track, lyrics or not (a constant load on a Chromecast); a late lyrics answer after a skip could replace the current track's lyrics.
  - Listings: plain-text descriptions (radio, playlist, podcast episode rows) were re-parsed through markdown, DOMPurify and a DOM parser on every row render, about a millisecond each; now kept per text.
  - After an A-Z jump the list view keeps every loaded page in the document; off-screen rows are now skipped by the browser (`content-visibility: auto`). Not tried in a browser.

- Sleep timer can stop at a boundary instead of after a fixed time: the end of the playing track (or chapter, in an audiobook), the end of the playing album, or "finish within" 15 to 120 minutes, which stops after the last track or chapter that ends inside that time (a 30 minute budget over four-minute tracks stops after seven). If no boundary fits the time, it is an ordinary countdown. A pause during the countdown moves the stop; the timer looks again when it fires. Server command `players/sleep_timer/set` takes a new `mode` (`duration`, `track_end`, `album_end`, `fit`); the countdown shows the expected stop. Server 0014, frontend 0010. Not tried on a device: the stop may cut up to about a second off the end of the track.

- A-Z strip on the library playlists listing (Soittolistat), like artists and albums. Playlists mirrored from Spotify number in the hundreds. Not tried in a browser.

- Loudness Analysis can now be disabled (Settings > Audio analysis > Loudness Analysis > Disable). It reads whole files through the media server, and the user does not use volume normalisation. Tracks that already have stored loudness keep it.

- A-Z strip on a playlist's tracks when sorted by name (jump to a letter, scroll up and down from it), same strip as artists and albums.

- Opening a big playlist no longer loads every track at once. The contents load 50 at a
  time from a new server command, `music/playlists/playlist_tracks_page`, in the chosen
  order and with the search text. Untested in a browser: the scroll loading needs a look
  on the running add-on. Album-disc grouping is off in that view.

- Spotify Soloist: a capture that goes quiet is logged at debug level after 5 s (engine
  state, sink state, cushion fill), and again when the silence ends. Diagnostic only; playback
  is unchanged. Adds a test that Soloist's own 30 s stall guard fires before the stream's
  20 s watchdog. That test fails until the timeout is decided. Not tried on the add-on.

- A now-playing dashboard on a Chromecast is closed, and the receiver app quit, once nothing has
  played on the device for 30 minutes (server 0013). A Cast receiver loops its keepalive video
  for as long as a dashboard is open, and each restart of it woke an amplifier wired to the
  bedroom device all night. The time is a Chromecast provider setting, "Close the now-playing
  dashboard when idle (minutes)", default 30, and 0 keeps dashboards open. Party and quiz
  dashboards are left alone. Taking effect needs a provider reload. The keepalive itself is
  played by the receiver app (hosted by Music Assistant), so it cannot be switched off from the
  server. Not tried on a device.

- A-Z strip on a playlist sorted by artist or album (frontend 0009, server 0012): a jump to K means
  artists (or albums) starting with K, not track titles. The server files each item under the
  name the order follows, with the same accent folding as the sort, and gets the descending
  forms artist_desc and album_desc so the listing can page upwards from a jump. Library
  listings keep to the name orders. Not tried in a browser.

- Now-playing dashboard redesign (frontend 0008): the portrait fills the left half of the screen
  edge to edge and fades into the background, with the album cover as a thumbnail on it; text,
  lyrics and timeline sit on the right. The picture is requested at 1024 px so it is sharp, the
  lyrics are scaled to the column, and titles use Syne with Outfit for the rest (both embedded,
  SIL OFL 1.1). Needs an HTTPS Base URL on the MA server for the Cast dashboard to load this
  frontend at all (Settings > Core > Web server > Internal URL); through Remote Access the
  Chromecast loads the official dashboard instead. Layout checked in a static render, not on a TV.

- Now-playing dashboard: the artwork is the artist's portrait (album art when there is none),
  sized to cover about half a 16:9 screen, with the text and timeline beside it in landscape.
  Under the title it shows the stream format (codec, sample rate, bit depth for lossless,
  bitrate), and it shows the track's lyrics, fetched once per track. Needs server patch 0011,
  which puts the format and artist image into the media's custom data. Not tried on a TV yet;
  the lyrics clock is untested in a browser.

- Numbered jump strip on a playlist sorted by position: 1  51  101 and so on, one chip per
  page of 50. A tap loads from that offset and scrolls to it, and scrolling on continues
  from there. Shown only for playlists longer than 50 items, and hidden while a search is
  active. The default sort stays position. Needs a new server command,
  `music/playlists/playlist_tracks_count`, which reads the whole playlist once to count it.
  Not tried in a browser. Known gaps: the strip shows every chip in one scrolling row, not
  a shortened "+" form; the lit chip is the last one tapped, not the one in view; and
  "select all" after a jump selects only from that page onwards.

- "Select all" on a paged playlist now asks for confirmation above 250 items, because the
  playlist's total is known. Not tried in a browser.

Repository and tooling only; none of this changes the add-on image.

- Licensed under Apache-2.0 (matching upstream). Patches to Navidrome stay GPL-3.0
  and patches to MPD stay GPL-2.0-or-later, as derivative works.
- Navidrome patch for serving DTS multichannel files with correct metadata
  (`patches/navidrome/`).
- The publish build now rebases before pushing the version bump, so a push to
  `main` during a build no longer leaves the add-on on the previous version.
- Only `patches/server/` and `patches/frontend/` changes start a publish build.
- New publish gate: a regression test that MPD players offer multichannel output
  and 96/192 kHz 24-bit rates (patch 0123).
- Native MPD build for the Mac, Denon audio-format watcher, HAOS multichannel
  test app, 5.1 channel-identification test media, and multichannel docs.
- The prototype MPD-to-mpv bridge moved to its own repo, `ma-mpv-player`.

## [2.10.5-upnext.2] - 2026-10-04

Image published, but the add-on was never pointed at it (the build's push lost a
race). Identical to 2.10.5-upnext.1; skip it.

## [2.10.5-upnext.1] - 2026-10-02

- Upstream 2.10.5.
- HVSC: tracks carry scrobble-ready metadata.
- DSD multichannel patch rebased onto 2.10.5.

## [2.10.4-upnext.20] - 2026-10-02

- HVSC: the SID fade-out stream is now included in the provider.

## [2.10.4-upnext.19] - 2026-10-02

- HVSC renders at 48 kHz and lets MA adapt to each player; sample rate is a setting.
- HVSC local SID path is optional.
- Looped SID tunes fade out at the configured track limit; disabling fade is honoured.

## [2.10.4-upnext.18] - 2026-10-02

- HVSC tunes render with upstream SIDLite; configurable stereo widening.

## [2.10.4-upnext.17] - 2026-10-02

- HVSC browse paths fixed.

## [2.10.4-upnext.16] - 2026-10-01

- HVSC provider no longer fails on a ConfigEntry attribute error.

## [2.10.4-upnext.15] - 2026-10-01

- New High Voltage SID Collection (HVSC) music provider.

## [2.10.4-upnext.14] - 2026-09-28

- MPD players can be set to multichannel output.

## [2.10.4-upnext.13] - 2026-09-27

- Random-ordered library listings no longer fail with a NameError.

## [2.10.4-upnext.12] - 2026-09-27

- Multichannel PCM is preserved end to end, and DSD is converted safely
  (stereo and multichannel).

## [2.10.4-upnext.11] - 2026-09-25

- The Music Assistant panel is shown to standard (non-admin) HA users.

## [2.10.4-upnext.10] - 2026-09-25

- A-Z browsing for podcasts.

## [2.10.4-upnext.9] - 2026-09-25

- Scrolling back up in a jumped A-Z list view loads the earlier pages correctly.

## [2.10.4-upnext.8] - 2026-09-25

- A-Z paging disabled for audiobooks, where it was unreliable.

## [2.10.4-upnext.7] - 2026-09-24

- Radio A-Z jump fixed; views where the jump was unreliable no longer show the strip.

## [2.10.4-upnext.6] - 2026-09-24

- The A-Z jump lands on the letter's first item, also in descending order; the
  listing header stays pinned.

## [2.10.4-upnext.5] - 2026-09-24

- The A-Z strip follows the scroll. The add-on is renamed Music Assistant+.

## [2.10.4-upnext.4] - 2026-09-24

- A jumped listing can be scrolled back up; the A-Z strip is pinned.

## [2.10.4-upnext.3] - 2026-09-23

- Picking a letter jumps to it instead of filtering the list.

## [2.10.4-upnext.2] - 2026-09-23

- First-letter navigation for library listings.

## [2.10.4-upnext.1] - 2026-09-18

- Upstream 2.10.4.

## [2.10.3-upnext.1] - 2026-09-12

- Upstream 2.10.3.

## [2.10.2-upnext.1] - 2026-09-04

- Upstream 2.10.2. HA's update dialog now shows what is in each update.

## [2.10.1-upnext.1] - 2026-08-29

- Upstream 2.10.1. The build checks for upstream releases daily instead of weekly.

## [2.10.0-upnext.4] - 2026-08-28

- Podcast episode subtitles no longer show raw feed markup.

## [2.10.0-upnext.3] - 2026-08-28

- A user-supplied `app_vars.json` in the add-on data directory is used.

## [2.10.0-upnext.2] - 2026-08-28

- Ingress sign-in fixed; the add-on has an icon.

## [2.10.0-upnext.1] - 2026-08-27

- First build from upstream stable 2.10.0 with the Pocket Casts Up Next patches.

## Audiobookshelf add-on

- 2.37.1 (2026-09-30), 2.37.0 (2026-09-29), 2.36.1 (2026-09-17), and 2.36.0
  (2026-08-29, first version).
