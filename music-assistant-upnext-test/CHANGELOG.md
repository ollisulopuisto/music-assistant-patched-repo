# Changelog

Music Assistant, rebuilt from upstream's own release with the patches in
[`patches/`](https://github.com/ollisulopuisto/music-assistant-patched-repo/tree/main/patches)
applied. Each entry names the upstream release it carries and the patches on top
of it.

## 2.11.3-upnext.2

Built from [Music Assistant 2.11.3](https://github.com/music-assistant/server/releases/tag/2.11.3), with these patches applied:

- **server** — Show the Pocket Casts Up Next queue as a podcast in the library
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide rows and order them
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the now-playing media
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle playback
- **server** — Sleep timer: stop at the end of a track, an album or a chapter
- **server** — Now-playing dashboard: watch the player it shows, not the Cast device
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records too
- **server** — Bound surround PCM buffers by the host's buffer preset
- **server** — Page a long playlist from memory instead of rebuilding it for every page
- **server** — Page a podcast's episodes from memory instead of rebuilding them for every page
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork, stream line and lyrics
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new type
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album, finish within a time
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only with lyrics, no stale lyrics
- **frontend** — Keep plain-text descriptions instead of re-parsing them on every row render
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip
- **frontend** — Show the Pocket Casts Up Next queue in the order it plays

### Upstream release notes for 2.11.3

#### 📦 Stable Release

_Changes since [2.11.2](https://github.com/music-assistant/server/releases/tag/2.11.2) · [See all commits](https://github.com/music-assistant/server/compare/2.11.2...2.11.3)_

##### 🐛 Bugfixes

- Keep live stream now-playing info up to date on players without a position (by @ryanmac8 in #8908)
- Fix liked Spotify songs that could not be removed from the library (by @marcelveldt in #9311)
- Fix playback stutter while Plex loads search results, albums and artists (by @marcelveldt in #9342)
- Fix HEOS failing on 2GB of continuous WAV data  (by @Tommatheussen in #9367)
- Stop asking ListenBrainz for an artist's top tracks (by @marcelveldt in #9378)
- Show an external source when another app plays to a Sonos speaker (by @jbergler in #9385)
- Keep AirPlay speakers in their group when they briefly drop off the network (by @marcelveldt in #9393)
- Keep a skip when music is added to the queue right after it (by @marcelveldt in #9394)
- Fix QQ Music recommendation rows failing once they are cached (by @Rustam751 in #9404)
- Stop WLED Audio Sync repeating the last frame when frames stop coming (by @Rustam751 in #9405)
- Fix clearing a like on a track or radio station played from a URL (by @marcelveldt in #9423)
- Show accented and non-Latin characters correctly on UPnP/DLNA players (by @marcelveldt in #9427)
- Continue music after an announcement to a group that isn't playing (by @marcelveldt in #9429)
- Fix Plexamp draining the phone battery while it controls a Plex Connect player (by @marcelveldt in #9432)
- Keep the Spotify app's volume in step when you change one speaker of a group (by @marcelveldt in #9433)
- Bring a Sonos Port back into its AirPlay group after a network outage (by @marcelveldt in #9438)
- Avoid unnecessary lookups after a restart or when a music service was down (by @OzGav in #9442)
- Bring WiiM speakers back as their own players after the main speaker of their set is removed (by @marcelveldt in #9452)
- Send 24-bit audio to a player that only accepts 24-bit (by @marcelveldt in #9453)
- Keep an Endless Mix from one track going when its similar tracks were played recently (by @marcelveldt in #9456)
- Show embedded covers from a WebDAV share when Verify SSL is off (by @marcelveldt in #9471)
- Fix a short dropout at the start of Spotify tracks on a Raspberry Pi 5 (by @marcelveldt in #9480)
- Round volume reported by Home Assistant and DLNA players (by @luismanuel001 in #9485)
- Fix lossless playback staying silent on some Google Cast speakers (by @marcelveldt in #9488)
- Count a password sign-in attempt from the moment it starts (by @marcelveldt in #9499)
- Fix Spotify podcast episodes sometimes starting partway through (by @joepadmiraal in #9503)
- Fix radio stations that are slow to answer not starting (by @marcelveldt in #9510)

##### 🎨 Frontend Changes

- Don't offer an admin players outside their player filter in the group controls (by @chriguschneider in [#3799](https://github.com/music-assistant/frontend/pull/3799))
- Make the title on detail pages selectable again (by @marcelveldt in [#3807](https://github.com/music-assistant/frontend/pull/3807))
- Fix locked group volume when the leading player has no volume control (by @marcelveldt in [#3776](https://github.com/music-assistant/frontend/pull/3776))
- Hide the "Known issues" button for community providers (by @marcelveldt in [#3818](https://github.com/music-assistant/frontend/pull/3818))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>15 changes</summary>

- Sync the library of streaming services once a day instead of twice (by @marcelveldt in #9346)
- Send fewer requests to ARD Audiothek for podcast episodes (by @marcelveldt in #9327)
- Send fewer requests to Storytel (by @marcelveldt in #9329)
- Leave more personal details out of the diagnostics report (by @marcelveldt in #9333)
- Let every music provider skip a library sync when nothing changed (by @marcelveldt in #9343)
- Read only what is new from a Spotify library after a change (by @marcelveldt in #9345)
- Don't keep restarting a Sonos speaker that can't reach Music Assistant (by @marcelveldt in #9349)
- Skip the Qobuz library sync when the favourites did not change (by @marcelveldt in #9353)
- Skip the Tidal library sync when the collection did not change (by @marcelveldt in #9354)
- Skip the Spotify library sync when the library did not change (by @marcelveldt in #9356)
- Keep a Tidal track in the library after Tidal replaced its id (by @marcelveldt in #9359)
- Skip an unchanged library sync again when the same item keeps failing (by @marcelveldt in #9389)
- YouTube Music: pace every request of a library sync (by @marcelveldt in #9392)
- Don't show an AirPlay Receiver as paused right after it starts (by @marcelveldt in #9399)
- Reconnect a browser or app player when its user's access changes (by @marcelveldt in #9501)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@OzGav, @Rustam751, @Tommatheussen, @chriguschneider, @jbergler, @joepadmiraal, @luismanuel001, @marcelveldt, @ryanmac8

## 2.11.3-upnext.1

Built from [Music Assistant 2.11.3](https://github.com/music-assistant/server/releases/tag/2.11.3), with these patches applied:

- **server** — Show the Pocket Casts Up Next queue as a podcast in the library
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide rows and order them
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the now-playing media
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle playback
- **server** — Sleep timer: stop at the end of a track, an album or a chapter
- **server** — Now-playing dashboard: watch the player it shows, not the Cast device
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records too
- **server** — Bound surround PCM buffers by the host's buffer preset
- **server** — Page a long playlist from memory instead of rebuilding it for every page
- **server** — Page a podcast's episodes from memory instead of rebuilding them for every page
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork, stream line and lyrics
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new type
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album, finish within a time
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only with lyrics, no stale lyrics
- **frontend** — Keep plain-text descriptions instead of re-parsing them on every row render
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip
- **frontend** — Show the Pocket Casts Up Next queue in the order it plays

### Upstream release notes for 2.11.3

#### 📦 Stable Release

_Changes since [2.11.2](https://github.com/music-assistant/server/releases/tag/2.11.2) · [See all commits](https://github.com/music-assistant/server/compare/2.11.2...2.11.3)_

##### 🐛 Bugfixes

- Keep live stream now-playing info up to date on players without a position (by @ryanmac8 in #8908)
- Fix liked Spotify songs that could not be removed from the library (by @marcelveldt in #9311)
- Fix playback stutter while Plex loads search results, albums and artists (by @marcelveldt in #9342)
- Fix HEOS failing on 2GB of continuous WAV data  (by @Tommatheussen in #9367)
- Stop asking ListenBrainz for an artist's top tracks (by @marcelveldt in #9378)
- Show an external source when another app plays to a Sonos speaker (by @jbergler in #9385)
- Keep AirPlay speakers in their group when they briefly drop off the network (by @marcelveldt in #9393)
- Keep a skip when music is added to the queue right after it (by @marcelveldt in #9394)
- Fix QQ Music recommendation rows failing once they are cached (by @Rustam751 in #9404)
- Stop WLED Audio Sync repeating the last frame when frames stop coming (by @Rustam751 in #9405)
- Fix clearing a like on a track or radio station played from a URL (by @marcelveldt in #9423)
- Show accented and non-Latin characters correctly on UPnP/DLNA players (by @marcelveldt in #9427)
- Continue music after an announcement to a group that isn't playing (by @marcelveldt in #9429)
- Fix Plexamp draining the phone battery while it controls a Plex Connect player (by @marcelveldt in #9432)
- Keep the Spotify app's volume in step when you change one speaker of a group (by @marcelveldt in #9433)
- Bring a Sonos Port back into its AirPlay group after a network outage (by @marcelveldt in #9438)
- Avoid unnecessary lookups after a restart or when a music service was down (by @OzGav in #9442)
- Bring WiiM speakers back as their own players after the main speaker of their set is removed (by @marcelveldt in #9452)
- Send 24-bit audio to a player that only accepts 24-bit (by @marcelveldt in #9453)
- Keep an Endless Mix from one track going when its similar tracks were played recently (by @marcelveldt in #9456)
- Show embedded covers from a WebDAV share when Verify SSL is off (by @marcelveldt in #9471)
- Fix a short dropout at the start of Spotify tracks on a Raspberry Pi 5 (by @marcelveldt in #9480)
- Round volume reported by Home Assistant and DLNA players (by @luismanuel001 in #9485)
- Fix lossless playback staying silent on some Google Cast speakers (by @marcelveldt in #9488)
- Count a password sign-in attempt from the moment it starts (by @marcelveldt in #9499)
- Fix Spotify podcast episodes sometimes starting partway through (by @joepadmiraal in #9503)
- Fix radio stations that are slow to answer not starting (by @marcelveldt in #9510)

##### 🎨 Frontend Changes

- Don't offer an admin players outside their player filter in the group controls (by @chriguschneider in [#3799](https://github.com/music-assistant/frontend/pull/3799))
- Make the title on detail pages selectable again (by @marcelveldt in [#3807](https://github.com/music-assistant/frontend/pull/3807))
- Fix locked group volume when the leading player has no volume control (by @marcelveldt in [#3776](https://github.com/music-assistant/frontend/pull/3776))
- Hide the "Known issues" button for community providers (by @marcelveldt in [#3818](https://github.com/music-assistant/frontend/pull/3818))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>15 changes</summary>

- Sync the library of streaming services once a day instead of twice (by @marcelveldt in #9346)
- Send fewer requests to ARD Audiothek for podcast episodes (by @marcelveldt in #9327)
- Send fewer requests to Storytel (by @marcelveldt in #9329)
- Leave more personal details out of the diagnostics report (by @marcelveldt in #9333)
- Let every music provider skip a library sync when nothing changed (by @marcelveldt in #9343)
- Read only what is new from a Spotify library after a change (by @marcelveldt in #9345)
- Don't keep restarting a Sonos speaker that can't reach Music Assistant (by @marcelveldt in #9349)
- Skip the Qobuz library sync when the favourites did not change (by @marcelveldt in #9353)
- Skip the Tidal library sync when the collection did not change (by @marcelveldt in #9354)
- Skip the Spotify library sync when the library did not change (by @marcelveldt in #9356)
- Keep a Tidal track in the library after Tidal replaced its id (by @marcelveldt in #9359)
- Skip an unchanged library sync again when the same item keeps failing (by @marcelveldt in #9389)
- YouTube Music: pace every request of a library sync (by @marcelveldt in #9392)
- Don't show an AirPlay Receiver as paused right after it starts (by @marcelveldt in #9399)
- Reconnect a browser or app player when its user's access changes (by @marcelveldt in #9501)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@OzGav, @Rustam751, @Tommatheussen, @chriguschneider, @jbergler, @joepadmiraal, @luismanuel001, @marcelveldt, @ryanmac8

## 2.11.2-upnext.3

Built from [Music Assistant 2.11.2](https://github.com/music-assistant/server/releases/tag/2.11.2), with these patches applied:

- **server** — Show the Pocket Casts Up Next queue as a podcast in the library
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide rows and order them
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the now-playing media
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle playback
- **server** — Sleep timer: stop at the end of a track, an album or a chapter
- **server** — Now-playing dashboard: watch the player it shows, not the Cast device
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records too
- **server** — Bound surround PCM buffers by the host's buffer preset
- **server** — Page a long playlist from memory instead of rebuilding it for every page
- **server** — Page a podcast's episodes from memory instead of rebuilding them for every page
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork, stream line and lyrics
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new type
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album, finish within a time
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only with lyrics, no stale lyrics
- **frontend** — Keep plain-text descriptions instead of re-parsing them on every row render
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip
- **frontend** — Show the Pocket Casts Up Next queue in the order it plays

### Upstream release notes for 2.11.2

#### 📦 Stable Release

_Changes since [2.11.1](https://github.com/music-assistant/server/releases/tag/2.11.1) · [See all commits](https://github.com/music-assistant/server/compare/2.11.1...2.11.2)_

##### ⚠ Breaking Changes

- Alexa provider is deprecated. Switch to Alexa Devices from the Community Catalog (by @OzGav in #9181)

##### 🚀 Features and enhancements

- Keep syncing Spotify playlists when the shared app is rate limited (by @OzGav in #9182)
- Improve strict matching (by @OzGav in #9256)
- Use fewer requests when finding a song on another service (by @OzGav in #9258)

##### 🐛 Bugfixes

- Fix squeezelite players with a large audio buffer dropping out of their group (by @howels in #9172)
- Show SiriusXM live song titles when the song actually plays (by @MarvinSchenkel in #9073)
- Deezer: create playlists as private (by @jdaberkow in #9168)
- Fix some Sounds episode numbering bugs (by @kieranhogg in #9171)
- Fix gaps between tracks on DLNA players (by @marcelveldt in #9177)
- Play a Home Assistant TTS message once instead of as a radio station (by @marcelveldt in #9178)
- Play the playlists of a MusicMe library account (by @JulienDeveaux in #9183)
- Fix the fanart.tv personal API key being ignored (by @OzGav in #9184)
- TeddyCloud: option to skip the check of the SSL certificate (by @meiser79 in #9187)
- Offer the tuner as the input a MusicCast zone switches to (by @fmunkes in #9189)
- Free AmpliPi sources held by idle rooms when another room needs one (by @mcaulifn in #9198)
- Skip untitled YouTube Music home sections in recommendations (by @Rustam751 in #9205)
- Give each Pandora instance its own HTTP session (by @Rustam751 in #9206)
- Fix Local files sync failing after a folder is moved or renamed (by @MarvinSchenkel in #9207)
- Fix YouTube Music Fast stream profile not starting tracks (by @MarvinSchenkel in #9208)
- Show the newest Nugs.net shows first on an artist page (by @MarvinSchenkel in #9209)
- Keep a speaker group playing when the AirPlay speaker leading it fails (by @marcelveldt in #9216)
- Only follow stream URLs from radio playlists and keep URL inputs off local protocols (by @MarvinSchenkel in #9218)
- Play from another source when the Plex server is offline (by @marcelveldt in #9219)
- Open Home Assistant on a public URL for a sign-in from the External URL (by @Vivswan in #9221)
- Fix white noise on MPD players playing 24-bit uncompressed audio (by @MarvinSchenkel in #9222)
- Keep HEOS on Spotify after a stream disconnect (by @realholgi in #9226)
- Resume Spotify Connect after announcements (by @MarvinSchenkel in #9232)
- Fix server hanging on shutdown when Plex Connect started a player twice (by @MarvinSchenkel in #9250)
- Fix a short audio gap after a Spotify Mix transition on Spotify Connect (by @MarvinSchenkel in #9251)
- Keep both copies of an album in Local files when a file changes (by @MarvinSchenkel in #9252)
- Stop counting local files with ReplayGain tags as pending loudness analysis (by @MarvinSchenkel in #9253)
- Mount a network share again when a Local files track can't be found (by @MarvinSchenkel in #9254)
- Fix playlists on SMB shares disappearing when adding a track (by @MarvinSchenkel in #9255)
- Keep playing past a run of unplayable tracks (by @OzGav in #9259)
- Find iHeartRadio songs that have a version in their title (by @OzGav in #9265)
- Fix players and queues getting stuck after a speaker loses its connection (by @sacredserengeti in #9275)
- Fix Linn players showing as idle and stopping after one track over DLNA (by @MarvinSchenkel in #9286)
- Return a sync group to its speaker's input after an announcement (by @MarvinSchenkel in #9287)
- Fix stuttering on lossless radio stations with a high bitrate (by @marcelveldt in #9291)
- Fix a WiiM going silent or pausing its group after a short network loss (by @marcelveldt in #9293)
- Select an input like Line In on a sync group that isn't playing (by @marcelveldt in #9294)
- Bring back greyed-out Local files tracks once their file is found again (by @marcelveldt in #9298)
- Fix WLED Audio Sync setup asking for the port with a slider (by @marcelveldt in #9299)
- Keep the next track playing when the speaker leading a group leaves (by @marcelveldt in #9303)
- Fix songs that could not be removed from a Spotify playlist (by @marcelveldt in #9305)
- Fix the favorite button for a radio song found by song recognition (by @marcelveldt in #9306)
- Fix recommended music that would not play when each user has their own streaming account (by @marcelveldt in #9307)
- Keep HEOS speakers playing over HEOS after a short connection loss (by @marcelveldt in #9319)

##### 🎨 Frontend Changes

- Stop the Autoplay and Crossfade icon animations while playback is paused (by @MarvinSchenkel in [#3732](https://github.com/music-assistant/frontend/pull/3732))
- Show the player a live source belongs to in Browse (by @MarvinSchenkel in [#3700](https://github.com/music-assistant/frontend/pull/3700))
- Stop logging a remote mode timeout after the service worker answered (by @MarvinSchenkel in [#3674](https://github.com/music-assistant/frontend/pull/3674))
- Stop showing Reconnecting on a normal load from the Home Assistant sidebar (by @MarvinSchenkel in [#3673](https://github.com/music-assistant/frontend/pull/3673))
- Update the setup wizard hints now that Spotify Connect and AirPlay Receiver ask for speakers (by @marcelveldt in [#3681](https://github.com/music-assistant/frontend/pull/3681))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>5 changes</summary>

- Rebuild the base images every week when Python or Debian has updates (by @marcelveldt in #8973)
- Start a track added to a cleared queue from its beginning (by @marcelveldt in #9173)
- ⬆️ Update base image to 1.7.5 (by @musicassistant-bot[bot] in #9200)
- Update airplay-cli to v0.5.31 (by @musicassistant-bot[bot] in #9223)
- Use fewer Spotify requests for podcast episodes (by @OzGav in #9289)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@JulienDeveaux, @MarvinSchenkel, @OzGav, @Rustam751, @Vivswan, @fmunkes, @howels, @jdaberkow, @kieranhogg, @marcelveldt, @mcaulifn, @meiser79, @realholgi, @sacredserengeti

## 2.11.2-upnext.2

Built from [Music Assistant 2.11.2](https://github.com/music-assistant/server/releases/tag/2.11.2), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Exercise the restored album timer across pause and resume
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — Bound surround PCM buffers by the host's buffer preset
- **server** — Page a long playlist from memory instead of rebuilding it for
- **server** — Page a podcast's episodes from memory instead of rebuilding
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip

### Upstream release notes for 2.11.2

#### 📦 Stable Release

_Changes since [2.11.1](https://github.com/music-assistant/server/releases/tag/2.11.1) · [See all commits](https://github.com/music-assistant/server/compare/2.11.1...2.11.2)_

##### ⚠ Breaking Changes

- Alexa provider is deprecated. Switch to Alexa Devices from the Community Catalog (by @OzGav in #9181)

##### 🚀 Features and enhancements

- Keep syncing Spotify playlists when the shared app is rate limited (by @OzGav in #9182)
- Improve strict matching (by @OzGav in #9256)
- Use fewer requests when finding a song on another service (by @OzGav in #9258)

##### 🐛 Bugfixes

- Fix squeezelite players with a large audio buffer dropping out of their group (by @howels in #9172)
- Show SiriusXM live song titles when the song actually plays (by @MarvinSchenkel in #9073)
- Deezer: create playlists as private (by @jdaberkow in #9168)
- Fix some Sounds episode numbering bugs (by @kieranhogg in #9171)
- Fix gaps between tracks on DLNA players (by @marcelveldt in #9177)
- Play a Home Assistant TTS message once instead of as a radio station (by @marcelveldt in #9178)
- Play the playlists of a MusicMe library account (by @JulienDeveaux in #9183)
- Fix the fanart.tv personal API key being ignored (by @OzGav in #9184)
- TeddyCloud: option to skip the check of the SSL certificate (by @meiser79 in #9187)
- Offer the tuner as the input a MusicCast zone switches to (by @fmunkes in #9189)
- Free AmpliPi sources held by idle rooms when another room needs one (by @mcaulifn in #9198)
- Skip untitled YouTube Music home sections in recommendations (by @Rustam751 in #9205)
- Give each Pandora instance its own HTTP session (by @Rustam751 in #9206)
- Fix Local files sync failing after a folder is moved or renamed (by @MarvinSchenkel in #9207)
- Fix YouTube Music Fast stream profile not starting tracks (by @MarvinSchenkel in #9208)
- Show the newest Nugs.net shows first on an artist page (by @MarvinSchenkel in #9209)
- Keep a speaker group playing when the AirPlay speaker leading it fails (by @marcelveldt in #9216)
- Only follow stream URLs from radio playlists and keep URL inputs off local protocols (by @MarvinSchenkel in #9218)
- Play from another source when the Plex server is offline (by @marcelveldt in #9219)
- Open Home Assistant on a public URL for a sign-in from the External URL (by @Vivswan in #9221)
- Fix white noise on MPD players playing 24-bit uncompressed audio (by @MarvinSchenkel in #9222)
- Keep HEOS on Spotify after a stream disconnect (by @realholgi in #9226)
- Resume Spotify Connect after announcements (by @MarvinSchenkel in #9232)
- Fix server hanging on shutdown when Plex Connect started a player twice (by @MarvinSchenkel in #9250)
- Fix a short audio gap after a Spotify Mix transition on Spotify Connect (by @MarvinSchenkel in #9251)
- Keep both copies of an album in Local files when a file changes (by @MarvinSchenkel in #9252)
- Stop counting local files with ReplayGain tags as pending loudness analysis (by @MarvinSchenkel in #9253)
- Mount a network share again when a Local files track can't be found (by @MarvinSchenkel in #9254)
- Fix playlists on SMB shares disappearing when adding a track (by @MarvinSchenkel in #9255)
- Keep playing past a run of unplayable tracks (by @OzGav in #9259)
- Find iHeartRadio songs that have a version in their title (by @OzGav in #9265)
- Fix players and queues getting stuck after a speaker loses its connection (by @sacredserengeti in #9275)
- Fix Linn players showing as idle and stopping after one track over DLNA (by @MarvinSchenkel in #9286)
- Return a sync group to its speaker's input after an announcement (by @MarvinSchenkel in #9287)
- Fix stuttering on lossless radio stations with a high bitrate (by @marcelveldt in #9291)
- Fix a WiiM going silent or pausing its group after a short network loss (by @marcelveldt in #9293)
- Select an input like Line In on a sync group that isn't playing (by @marcelveldt in #9294)
- Bring back greyed-out Local files tracks once their file is found again (by @marcelveldt in #9298)
- Fix WLED Audio Sync setup asking for the port with a slider (by @marcelveldt in #9299)
- Keep the next track playing when the speaker leading a group leaves (by @marcelveldt in #9303)
- Fix songs that could not be removed from a Spotify playlist (by @marcelveldt in #9305)
- Fix the favorite button for a radio song found by song recognition (by @marcelveldt in #9306)
- Fix recommended music that would not play when each user has their own streaming account (by @marcelveldt in #9307)
- Keep HEOS speakers playing over HEOS after a short connection loss (by @marcelveldt in #9319)

##### 🎨 Frontend Changes

- Stop the Autoplay and Crossfade icon animations while playback is paused (by @MarvinSchenkel in [#3732](https://github.com/music-assistant/frontend/pull/3732))
- Show the player a live source belongs to in Browse (by @MarvinSchenkel in [#3700](https://github.com/music-assistant/frontend/pull/3700))
- Stop logging a remote mode timeout after the service worker answered (by @MarvinSchenkel in [#3674](https://github.com/music-assistant/frontend/pull/3674))
- Stop showing Reconnecting on a normal load from the Home Assistant sidebar (by @MarvinSchenkel in [#3673](https://github.com/music-assistant/frontend/pull/3673))
- Update the setup wizard hints now that Spotify Connect and AirPlay Receiver ask for speakers (by @marcelveldt in [#3681](https://github.com/music-assistant/frontend/pull/3681))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>5 changes</summary>

- Rebuild the base images every week when Python or Debian has updates (by @marcelveldt in #8973)
- Start a track added to a cleared queue from its beginning (by @marcelveldt in #9173)
- ⬆️ Update base image to 1.7.5 (by @musicassistant-bot[bot] in #9200)
- Update airplay-cli to v0.5.31 (by @musicassistant-bot[bot] in #9223)
- Use fewer Spotify requests for podcast episodes (by @OzGav in #9289)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@JulienDeveaux, @MarvinSchenkel, @OzGav, @Rustam751, @Vivswan, @fmunkes, @howels, @jdaberkow, @kieranhogg, @marcelveldt, @mcaulifn, @meiser79, @realholgi, @sacredserengeti

## 2.11.2-upnext.1

Built from [Music Assistant 2.11.2](https://github.com/music-assistant/server/releases/tag/2.11.2), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Exercise the restored album timer across pause and resume
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — Bound surround PCM buffers by the host's buffer preset
- **server** — Page a long playlist from memory instead of rebuilding it for
- **server** — Page a podcast's episodes from memory instead of rebuilding
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip

### Upstream release notes for 2.11.2

#### 📦 Stable Release

_Changes since [2.11.1](https://github.com/music-assistant/server/releases/tag/2.11.1) · [See all commits](https://github.com/music-assistant/server/compare/2.11.1...2.11.2)_

##### ⚠ Breaking Changes

- Alexa provider is deprecated. Switch to Alexa Devices from the Community Catalog (by @OzGav in #9181)

##### 🚀 Features and enhancements

- Keep syncing Spotify playlists when the shared app is rate limited (by @OzGav in #9182)
- Improve strict matching (by @OzGav in #9256)
- Use fewer requests when finding a song on another service (by @OzGav in #9258)

##### 🐛 Bugfixes

- Fix squeezelite players with a large audio buffer dropping out of their group (by @howels in #9172)
- Show SiriusXM live song titles when the song actually plays (by @MarvinSchenkel in #9073)
- Deezer: create playlists as private (by @jdaberkow in #9168)
- Fix some Sounds episode numbering bugs (by @kieranhogg in #9171)
- Fix gaps between tracks on DLNA players (by @marcelveldt in #9177)
- Play a Home Assistant TTS message once instead of as a radio station (by @marcelveldt in #9178)
- Play the playlists of a MusicMe library account (by @JulienDeveaux in #9183)
- Fix the fanart.tv personal API key being ignored (by @OzGav in #9184)
- TeddyCloud: option to skip the check of the SSL certificate (by @meiser79 in #9187)
- Offer the tuner as the input a MusicCast zone switches to (by @fmunkes in #9189)
- Free AmpliPi sources held by idle rooms when another room needs one (by @mcaulifn in #9198)
- Skip untitled YouTube Music home sections in recommendations (by @Rustam751 in #9205)
- Give each Pandora instance its own HTTP session (by @Rustam751 in #9206)
- Fix Local files sync failing after a folder is moved or renamed (by @MarvinSchenkel in #9207)
- Fix YouTube Music Fast stream profile not starting tracks (by @MarvinSchenkel in #9208)
- Show the newest Nugs.net shows first on an artist page (by @MarvinSchenkel in #9209)
- Keep a speaker group playing when the AirPlay speaker leading it fails (by @marcelveldt in #9216)
- Only follow stream URLs from radio playlists and keep URL inputs off local protocols (by @MarvinSchenkel in #9218)
- Play from another source when the Plex server is offline (by @marcelveldt in #9219)
- Open Home Assistant on a public URL for a sign-in from the External URL (by @Vivswan in #9221)
- Fix white noise on MPD players playing 24-bit uncompressed audio (by @MarvinSchenkel in #9222)
- Keep HEOS on Spotify after a stream disconnect (by @realholgi in #9226)
- Resume Spotify Connect after announcements (by @MarvinSchenkel in #9232)
- Fix server hanging on shutdown when Plex Connect started a player twice (by @MarvinSchenkel in #9250)
- Fix a short audio gap after a Spotify Mix transition on Spotify Connect (by @MarvinSchenkel in #9251)
- Keep both copies of an album in Local files when a file changes (by @MarvinSchenkel in #9252)
- Stop counting local files with ReplayGain tags as pending loudness analysis (by @MarvinSchenkel in #9253)
- Mount a network share again when a Local files track can't be found (by @MarvinSchenkel in #9254)
- Fix playlists on SMB shares disappearing when adding a track (by @MarvinSchenkel in #9255)
- Keep playing past a run of unplayable tracks (by @OzGav in #9259)
- Find iHeartRadio songs that have a version in their title (by @OzGav in #9265)
- Fix players and queues getting stuck after a speaker loses its connection (by @sacredserengeti in #9275)
- Fix Linn players showing as idle and stopping after one track over DLNA (by @MarvinSchenkel in #9286)
- Return a sync group to its speaker's input after an announcement (by @MarvinSchenkel in #9287)
- Fix stuttering on lossless radio stations with a high bitrate (by @marcelveldt in #9291)
- Fix a WiiM going silent or pausing its group after a short network loss (by @marcelveldt in #9293)
- Select an input like Line In on a sync group that isn't playing (by @marcelveldt in #9294)
- Bring back greyed-out Local files tracks once their file is found again (by @marcelveldt in #9298)
- Fix WLED Audio Sync setup asking for the port with a slider (by @marcelveldt in #9299)
- Keep the next track playing when the speaker leading a group leaves (by @marcelveldt in #9303)
- Fix songs that could not be removed from a Spotify playlist (by @marcelveldt in #9305)
- Fix the favorite button for a radio song found by song recognition (by @marcelveldt in #9306)
- Fix recommended music that would not play when each user has their own streaming account (by @marcelveldt in #9307)
- Keep HEOS speakers playing over HEOS after a short connection loss (by @marcelveldt in #9319)

##### 🎨 Frontend Changes

- Stop the Autoplay and Crossfade icon animations while playback is paused (by @MarvinSchenkel in [#3732](https://github.com/music-assistant/frontend/pull/3732))
- Show the player a live source belongs to in Browse (by @MarvinSchenkel in [#3700](https://github.com/music-assistant/frontend/pull/3700))
- Stop logging a remote mode timeout after the service worker answered (by @MarvinSchenkel in [#3674](https://github.com/music-assistant/frontend/pull/3674))
- Stop showing Reconnecting on a normal load from the Home Assistant sidebar (by @MarvinSchenkel in [#3673](https://github.com/music-assistant/frontend/pull/3673))
- Update the setup wizard hints now that Spotify Connect and AirPlay Receiver ask for speakers (by @marcelveldt in [#3681](https://github.com/music-assistant/frontend/pull/3681))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>5 changes</summary>

- Rebuild the base images every week when Python or Debian has updates (by @marcelveldt in #8973)
- Start a track added to a cleared queue from its beginning (by @marcelveldt in #9173)
- ⬆️ Update base image to 1.7.5 (by @musicassistant-bot[bot] in #9200)
- Update airplay-cli to v0.5.31 (by @musicassistant-bot[bot] in #9223)
- Use fewer Spotify requests for podcast episodes (by @OzGav in #9289)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@JulienDeveaux, @MarvinSchenkel, @OzGav, @Rustam751, @Vivswan, @fmunkes, @howels, @jdaberkow, @kieranhogg, @marcelveldt, @mcaulifn, @meiser79, @realholgi, @sacredserengeti

## 2.11.1-upnext.4

Built from [Music Assistant 2.11.1](https://github.com/music-assistant/server/releases/tag/2.11.1), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Exercise the restored album timer across pause and resume
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — Bound surround PCM buffers by the host's buffer preset
- **server** — Page a long playlist from memory instead of rebuilding it for
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip

### Upstream release notes for 2.11.1

#### 📦 Stable Release

_Changes since [2.11.0](https://github.com/music-assistant/server/releases/tag/2.11.0)_

##### 🐛 Bugfixes

- Clear the Sendspin cover when the next image can't be decoded (by @MarvinSchenkel in #9035)
- Start multipart audiobooks with many chapters faster (by @marcelveldt in #9056)
- Fix ListenBrainz scrobbler not loading when the Base URL includes the API path (by @marcelveldt in #9057)
- Clean up community providers that are now built into Music Assistant (by @marcelveldt in #9060)
- Resume multipart audiobooks faster (by @marcelveldt in #9062)
- Restore the player volume after an announcement when the Spotify Connect session has ended (by @MarvinSchenkel in #9068)
- TeddyCloud: sign in when the web login is turned on (by @meiser79 in #9069)
- Let speakers that reconnect quickly rejoin a playing sync group (by @MarvinSchenkel in #9070)
- Start AirPlay on an Edifier at its own volume instead of its last AirPlay level (by @marcelveldt in #9072)
- Keep live and other versions apart when merging tracks of one recording (by @MarvinSchenkel in #9084)
- Raumfeld: absorb a room's renderer that returned under a new id (by @Simanias in #9085)
- Fix static on Squeezelite players playing uncompressed audio (by @marcelveldt in #9089)
- Fix iHeartRadio station title showing the raw now playing cart (by @MarvinSchenkel in #9092)
- Migrate SiriusXM favorites saved before the aiosxm swap (by @MizterB in #9096)
- Fix HomePods stuck on playing after an iPhone stops AirPlaying to them (by @marcelveldt in #9097)
- Stop AcoustID from giving live and acoustic files the studio recording (by @marcelveldt in #9098)
- Fix Sonos speakers dropping out of a group with Sendspin or AirPlay speakers (by @marcelveldt in #9106)
- Fix playing to a group with an Arylic or other older LinkPlay speaker (by @marcelveldt in #9110)
- Fix Bluesound players not playing with the default playback quality (by @marcelveldt in #9112)
- Fix tracks playing twice on some DLNA renderers (by @marcelveldt in #9113)
- Fix beeps at track changes on Sonos S1 speakers (by @marcelveldt in #9115)
- Fix AI Radio clips restarting on grouped Sonos speakers (by @marcelveldt in #9116)
- Ask which players to use when adding Spotify Connect or AirPlay Receiver (by @marcelveldt in #9117)
- Fix repeat and tracks without artwork when controlling from a Snapcast client (by @marcelveldt in #9121)
- Fix Plex login for an owned server that plex.tv lists as a sync device (by @MarvinSchenkel in #9128)
- Fix DLNA players refusing to play uncompressed audio (by @marcelveldt in #9135)
- Treat station logos Pillow can't decode as missing artwork (by @MarvinSchenkel in #9137)
- Fix dropouts on HLS radio stations that deliver their audio slowly (by @marcelveldt in #9138)
- Fix slow album pages for users with many favorites (by @marcelveldt in #9139)
- Fix Music Quiz games that can't start with music not shared with guests (by @marcelveldt in #9143)
- Play ambient sounds endlessly instead of repeating a 30 second clip (by @marcelveldt in #9144)
- Fix MusicMe sign-in (by @JulienDeveaux in #9145)
- Stop listing screen-only Sendspin devices as audio outputs (by @marcelveldt in #9148)
- Let the Pocket Casts Up Next and other special folders be played from the UI (by @MarvinSchenkel in #9149)
- Fix radio stopping after about 10 minutes on Fully Kiosk (by @marcelveldt in #9150)
- Keep playback responsive while scanning large local music libraries (by @MarvinSchenkel in #9152)

##### 🎨 Frontend Changes

- Show every editable playlist in the Add to playlist dialog (by @MarvinSchenkel in [#3684](https://github.com/music-assistant/frontend/pull/3684))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>8 changes</summary>

- Read the base image version from the Dockerfile in tests and releases (by @marcelveldt in #8910)
- Install Debian updates in the base image and never overwrite a base image version (by @marcelveldt in #8972)
- Pull BuildKit from a Docker Hub mirror in image builds (by @marcelveldt in #9055)
- Log why a Spotify track gave no audio (by @marcelveldt in #9101)
- Show the Spotify Connect engines in the diagnostics report (by @marcelveldt in #9102)
- Ask to pair Spotify again when Spotify refused the stored login (by @marcelveldt in #9107)
- Update the Spotify Soloist engine right away when it is still on version 1 (by @marcelveldt in #9134)
- Keep the MusicBrainz linking tests off the network (by @marcelveldt in #9158)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@JulienDeveaux, @MarvinSchenkel, @MizterB, @Simanias, @marcelveldt, @meiser79

## 2.11.1-upnext.3

Built from [Music Assistant 2.11.1](https://github.com/music-assistant/server/releases/tag/2.11.1), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Exercise the restored album timer across pause and resume
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Bound surround PCM buffers by the host's buffer preset
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip

### Upstream release notes for 2.11.1

#### 📦 Stable Release

_Changes since [2.11.0](https://github.com/music-assistant/server/releases/tag/2.11.0)_

##### 🐛 Bugfixes

- Clear the Sendspin cover when the next image can't be decoded (by @MarvinSchenkel in #9035)
- Start multipart audiobooks with many chapters faster (by @marcelveldt in #9056)
- Fix ListenBrainz scrobbler not loading when the Base URL includes the API path (by @marcelveldt in #9057)
- Clean up community providers that are now built into Music Assistant (by @marcelveldt in #9060)
- Resume multipart audiobooks faster (by @marcelveldt in #9062)
- Restore the player volume after an announcement when the Spotify Connect session has ended (by @MarvinSchenkel in #9068)
- TeddyCloud: sign in when the web login is turned on (by @meiser79 in #9069)
- Let speakers that reconnect quickly rejoin a playing sync group (by @MarvinSchenkel in #9070)
- Start AirPlay on an Edifier at its own volume instead of its last AirPlay level (by @marcelveldt in #9072)
- Keep live and other versions apart when merging tracks of one recording (by @MarvinSchenkel in #9084)
- Raumfeld: absorb a room's renderer that returned under a new id (by @Simanias in #9085)
- Fix static on Squeezelite players playing uncompressed audio (by @marcelveldt in #9089)
- Fix iHeartRadio station title showing the raw now playing cart (by @MarvinSchenkel in #9092)
- Migrate SiriusXM favorites saved before the aiosxm swap (by @MizterB in #9096)
- Fix HomePods stuck on playing after an iPhone stops AirPlaying to them (by @marcelveldt in #9097)
- Stop AcoustID from giving live and acoustic files the studio recording (by @marcelveldt in #9098)
- Fix Sonos speakers dropping out of a group with Sendspin or AirPlay speakers (by @marcelveldt in #9106)
- Fix playing to a group with an Arylic or other older LinkPlay speaker (by @marcelveldt in #9110)
- Fix Bluesound players not playing with the default playback quality (by @marcelveldt in #9112)
- Fix tracks playing twice on some DLNA renderers (by @marcelveldt in #9113)
- Fix beeps at track changes on Sonos S1 speakers (by @marcelveldt in #9115)
- Fix AI Radio clips restarting on grouped Sonos speakers (by @marcelveldt in #9116)
- Ask which players to use when adding Spotify Connect or AirPlay Receiver (by @marcelveldt in #9117)
- Fix repeat and tracks without artwork when controlling from a Snapcast client (by @marcelveldt in #9121)
- Fix Plex login for an owned server that plex.tv lists as a sync device (by @MarvinSchenkel in #9128)
- Fix DLNA players refusing to play uncompressed audio (by @marcelveldt in #9135)
- Treat station logos Pillow can't decode as missing artwork (by @MarvinSchenkel in #9137)
- Fix dropouts on HLS radio stations that deliver their audio slowly (by @marcelveldt in #9138)
- Fix slow album pages for users with many favorites (by @marcelveldt in #9139)
- Fix Music Quiz games that can't start with music not shared with guests (by @marcelveldt in #9143)
- Play ambient sounds endlessly instead of repeating a 30 second clip (by @marcelveldt in #9144)
- Fix MusicMe sign-in (by @JulienDeveaux in #9145)
- Stop listing screen-only Sendspin devices as audio outputs (by @marcelveldt in #9148)
- Let the Pocket Casts Up Next and other special folders be played from the UI (by @MarvinSchenkel in #9149)
- Fix radio stopping after about 10 minutes on Fully Kiosk (by @marcelveldt in #9150)
- Keep playback responsive while scanning large local music libraries (by @MarvinSchenkel in #9152)

##### 🎨 Frontend Changes

- Show every editable playlist in the Add to playlist dialog (by @MarvinSchenkel in [#3684](https://github.com/music-assistant/frontend/pull/3684))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>8 changes</summary>

- Read the base image version from the Dockerfile in tests and releases (by @marcelveldt in #8910)
- Install Debian updates in the base image and never overwrite a base image version (by @marcelveldt in #8972)
- Pull BuildKit from a Docker Hub mirror in image builds (by @marcelveldt in #9055)
- Log why a Spotify track gave no audio (by @marcelveldt in #9101)
- Show the Spotify Connect engines in the diagnostics report (by @marcelveldt in #9102)
- Ask to pair Spotify again when Spotify refused the stored login (by @marcelveldt in #9107)
- Update the Spotify Soloist engine right away when it is still on version 1 (by @marcelveldt in #9134)
- Keep the MusicBrainz linking tests off the network (by @marcelveldt in #9158)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@JulienDeveaux, @MarvinSchenkel, @MizterB, @Simanias, @marcelveldt, @meiser79

## 2.11.1-upnext.2

Built from [Music Assistant 2.11.1](https://github.com/music-assistant/server/releases/tag/2.11.1), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Exercise the restored album timer across pause and resume
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip

### Upstream release notes for 2.11.1

#### 📦 Stable Release

_Changes since [2.11.0](https://github.com/music-assistant/server/releases/tag/2.11.0)_

##### 🐛 Bugfixes

- Clear the Sendspin cover when the next image can't be decoded (by @MarvinSchenkel in #9035)
- Start multipart audiobooks with many chapters faster (by @marcelveldt in #9056)
- Fix ListenBrainz scrobbler not loading when the Base URL includes the API path (by @marcelveldt in #9057)
- Clean up community providers that are now built into Music Assistant (by @marcelveldt in #9060)
- Resume multipart audiobooks faster (by @marcelveldt in #9062)
- Restore the player volume after an announcement when the Spotify Connect session has ended (by @MarvinSchenkel in #9068)
- TeddyCloud: sign in when the web login is turned on (by @meiser79 in #9069)
- Let speakers that reconnect quickly rejoin a playing sync group (by @MarvinSchenkel in #9070)
- Start AirPlay on an Edifier at its own volume instead of its last AirPlay level (by @marcelveldt in #9072)
- Keep live and other versions apart when merging tracks of one recording (by @MarvinSchenkel in #9084)
- Raumfeld: absorb a room's renderer that returned under a new id (by @Simanias in #9085)
- Fix static on Squeezelite players playing uncompressed audio (by @marcelveldt in #9089)
- Fix iHeartRadio station title showing the raw now playing cart (by @MarvinSchenkel in #9092)
- Migrate SiriusXM favorites saved before the aiosxm swap (by @MizterB in #9096)
- Fix HomePods stuck on playing after an iPhone stops AirPlaying to them (by @marcelveldt in #9097)
- Stop AcoustID from giving live and acoustic files the studio recording (by @marcelveldt in #9098)
- Fix Sonos speakers dropping out of a group with Sendspin or AirPlay speakers (by @marcelveldt in #9106)
- Fix playing to a group with an Arylic or other older LinkPlay speaker (by @marcelveldt in #9110)
- Fix Bluesound players not playing with the default playback quality (by @marcelveldt in #9112)
- Fix tracks playing twice on some DLNA renderers (by @marcelveldt in #9113)
- Fix beeps at track changes on Sonos S1 speakers (by @marcelveldt in #9115)
- Fix AI Radio clips restarting on grouped Sonos speakers (by @marcelveldt in #9116)
- Ask which players to use when adding Spotify Connect or AirPlay Receiver (by @marcelveldt in #9117)
- Fix repeat and tracks without artwork when controlling from a Snapcast client (by @marcelveldt in #9121)
- Fix Plex login for an owned server that plex.tv lists as a sync device (by @MarvinSchenkel in #9128)
- Fix DLNA players refusing to play uncompressed audio (by @marcelveldt in #9135)
- Treat station logos Pillow can't decode as missing artwork (by @MarvinSchenkel in #9137)
- Fix dropouts on HLS radio stations that deliver their audio slowly (by @marcelveldt in #9138)
- Fix slow album pages for users with many favorites (by @marcelveldt in #9139)
- Fix Music Quiz games that can't start with music not shared with guests (by @marcelveldt in #9143)
- Play ambient sounds endlessly instead of repeating a 30 second clip (by @marcelveldt in #9144)
- Fix MusicMe sign-in (by @JulienDeveaux in #9145)
- Stop listing screen-only Sendspin devices as audio outputs (by @marcelveldt in #9148)
- Let the Pocket Casts Up Next and other special folders be played from the UI (by @MarvinSchenkel in #9149)
- Fix radio stopping after about 10 minutes on Fully Kiosk (by @marcelveldt in #9150)
- Keep playback responsive while scanning large local music libraries (by @MarvinSchenkel in #9152)

##### 🎨 Frontend Changes

- Show every editable playlist in the Add to playlist dialog (by @MarvinSchenkel in [#3684](https://github.com/music-assistant/frontend/pull/3684))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>8 changes</summary>

- Read the base image version from the Dockerfile in tests and releases (by @marcelveldt in #8910)
- Install Debian updates in the base image and never overwrite a base image version (by @marcelveldt in #8972)
- Pull BuildKit from a Docker Hub mirror in image builds (by @marcelveldt in #9055)
- Log why a Spotify track gave no audio (by @marcelveldt in #9101)
- Show the Spotify Connect engines in the diagnostics report (by @marcelveldt in #9102)
- Ask to pair Spotify again when Spotify refused the stored login (by @marcelveldt in #9107)
- Update the Spotify Soloist engine right away when it is still on version 1 (by @marcelveldt in #9134)
- Keep the MusicBrainz linking tests off the network (by @marcelveldt in #9158)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@JulienDeveaux, @MarvinSchenkel, @MizterB, @Simanias, @marcelveldt, @meiser79

## 2.11.1-upnext.1

Built from [Music Assistant 2.11.1](https://github.com/music-assistant/server/releases/tag/2.11.1), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Exercise the restored album timer across pause and resume
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Initialize the numbered jump selector before its first watcher; exercise the rendered strip

### Upstream release notes for 2.11.1

#### 📦 Stable Release

_Changes since [2.11.0](https://github.com/music-assistant/server/releases/tag/2.11.0)_

##### 🐛 Bugfixes

- Clear the Sendspin cover when the next image can't be decoded (by @MarvinSchenkel in #9035)
- Start multipart audiobooks with many chapters faster (by @marcelveldt in #9056)
- Fix ListenBrainz scrobbler not loading when the Base URL includes the API path (by @marcelveldt in #9057)
- Clean up community providers that are now built into Music Assistant (by @marcelveldt in #9060)
- Resume multipart audiobooks faster (by @marcelveldt in #9062)
- Restore the player volume after an announcement when the Spotify Connect session has ended (by @MarvinSchenkel in #9068)
- TeddyCloud: sign in when the web login is turned on (by @meiser79 in #9069)
- Let speakers that reconnect quickly rejoin a playing sync group (by @MarvinSchenkel in #9070)
- Start AirPlay on an Edifier at its own volume instead of its last AirPlay level (by @marcelveldt in #9072)
- Keep live and other versions apart when merging tracks of one recording (by @MarvinSchenkel in #9084)
- Raumfeld: absorb a room's renderer that returned under a new id (by @Simanias in #9085)
- Fix static on Squeezelite players playing uncompressed audio (by @marcelveldt in #9089)
- Fix iHeartRadio station title showing the raw now playing cart (by @MarvinSchenkel in #9092)
- Migrate SiriusXM favorites saved before the aiosxm swap (by @MizterB in #9096)
- Fix HomePods stuck on playing after an iPhone stops AirPlaying to them (by @marcelveldt in #9097)
- Stop AcoustID from giving live and acoustic files the studio recording (by @marcelveldt in #9098)
- Fix Sonos speakers dropping out of a group with Sendspin or AirPlay speakers (by @marcelveldt in #9106)
- Fix playing to a group with an Arylic or other older LinkPlay speaker (by @marcelveldt in #9110)
- Fix Bluesound players not playing with the default playback quality (by @marcelveldt in #9112)
- Fix tracks playing twice on some DLNA renderers (by @marcelveldt in #9113)
- Fix beeps at track changes on Sonos S1 speakers (by @marcelveldt in #9115)
- Fix AI Radio clips restarting on grouped Sonos speakers (by @marcelveldt in #9116)
- Ask which players to use when adding Spotify Connect or AirPlay Receiver (by @marcelveldt in #9117)
- Fix repeat and tracks without artwork when controlling from a Snapcast client (by @marcelveldt in #9121)
- Fix Plex login for an owned server that plex.tv lists as a sync device (by @MarvinSchenkel in #9128)
- Fix DLNA players refusing to play uncompressed audio (by @marcelveldt in #9135)
- Treat station logos Pillow can't decode as missing artwork (by @MarvinSchenkel in #9137)
- Fix dropouts on HLS radio stations that deliver their audio slowly (by @marcelveldt in #9138)
- Fix slow album pages for users with many favorites (by @marcelveldt in #9139)
- Fix Music Quiz games that can't start with music not shared with guests (by @marcelveldt in #9143)
- Play ambient sounds endlessly instead of repeating a 30 second clip (by @marcelveldt in #9144)
- Fix MusicMe sign-in (by @JulienDeveaux in #9145)
- Stop listing screen-only Sendspin devices as audio outputs (by @marcelveldt in #9148)
- Let the Pocket Casts Up Next and other special folders be played from the UI (by @MarvinSchenkel in #9149)
- Fix radio stopping after about 10 minutes on Fully Kiosk (by @marcelveldt in #9150)
- Keep playback responsive while scanning large local music libraries (by @MarvinSchenkel in #9152)

##### 🎨 Frontend Changes

- Show every editable playlist in the Add to playlist dialog (by @MarvinSchenkel in [#3684](https://github.com/music-assistant/frontend/pull/3684))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>8 changes</summary>

- Read the base image version from the Dockerfile in tests and releases (by @marcelveldt in #8910)
- Install Debian updates in the base image and never overwrite a base image version (by @marcelveldt in #8972)
- Pull BuildKit from a Docker Hub mirror in image builds (by @marcelveldt in #9055)
- Log why a Spotify track gave no audio (by @marcelveldt in #9101)
- Show the Spotify Connect engines in the diagnostics report (by @marcelveldt in #9102)
- Ask to pair Spotify again when Spotify refused the stored login (by @marcelveldt in #9107)
- Update the Spotify Soloist engine right away when it is still on version 1 (by @marcelveldt in #9134)
- Keep the MusicBrainz linking tests off the network (by @marcelveldt in #9158)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@JulienDeveaux, @MarvinSchenkel, @MizterB, @Simanias, @marcelveldt, @meiser79

## 2.10.16-upnext.1

Built from [Music Assistant 2.10.16](https://github.com/music-assistant/server/releases/tag/2.10.16), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.16

#### ⚠️ Important Notes

This release fixes security issues in orjson, the JSON library Music Assistant uses, that were publicly disclosed today ([details](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/)). Please update as soon as possible.

---

#### 📦 Stable Release

_Changes since [2.10.15](https://github.com/music-assistant/server/releases/tag/2.10.15)_

##### 🐛 Bugfixes

- Use the patched meteorjson fork in place of orjson (by @marcelveldt in #8883)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@marcelveldt

## 2.10.15-upnext.1

Built from [Music Assistant 2.10.15](https://github.com/music-assistant/server/releases/tag/2.10.15), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.15

#### ⚠️ Important Notes

This is the last patch release of 2.10! Version 2.11 lands on December 16th, and we're throwing a release party at 21:00 CET. Keep an eye on the socials to join.

---

#### 📦 Stable Release

_Changes since [2.10.14](https://github.com/music-assistant/server/releases/tag/2.10.14)_

##### 🐛 Bugfixes

- Keep a WiiM seek from jumping ahead by the previous stream's position (by @GoatsAndMonkeys in #7271)
- Give each self-titled album its own folder in Local files (by @OzGav in #8294)
- Fix WebDAV setup failing for a share served at the server root (by @OzGav in #8295)
- Turn Smart Fades off on systems below its recommended hardware (by @marcelveldt in #8369)
- Back off when refreshing the SoundCloud access token fails (by @MarvinSchenkel in #8434)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@GoatsAndMonkeys, @MarvinSchenkel, @OzGav, @marcelveldt

## 2.10.14-upnext.1

Built from [Music Assistant 2.10.14](https://github.com/music-assistant/server/releases/tag/2.10.14), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.14

#### 📦 Stable Release

_Changes since [2.10.13](https://github.com/music-assistant/server/releases/tag/2.10.13)_

##### 🚀 Features and enhancements

- Sync uploaded YouTube Music music into the library (by @MarvinSchenkel in #8114)

##### 🐛 Bugfixes

- Decode HTML entities in radio stream titles (by @zackwag in #7868)
- Stop an announcement to an AirPlay group from resuming the old queue (by @MarvinSchenkel in #7959)
- Sync Audible audiobooks that have no cover image (by @MarvinSchenkel in #7993)
- Keep HEOS groups in sync after the controller reconnects (by @MarvinSchenkel in #7994)
- Add a Bluesound player that doesn't answer at startup as unavailable (by @MarvinSchenkel in #7995)
- Keep adding Bluesound players when a stereo pair speaker has no presets (by @MarvinSchenkel in #7996)
- Don't create dashboard displays for Chromecast Audio and Home Mini speakers (by @MarvinSchenkel in #7997)
- Stop the queue when another device takes over Spotify playback (by @MarvinSchenkel in #8007)
- Keep a group playing when a play request on one of its speakers cannot start (by @marcelveldt in #8019)
- Keep Spotify Connect paused when a speaker reopens its stream (by @marcelveldt in #8049)
- Deezer: fix audiobooks stopping after the first chapter (by @jdaberkow in #8054)
- Fix missing last track when a CUE sheet lists one file per track (by @OzGav in #8057)
- Fix the AirPlay Receiver sometimes not starting or stopping playback (by @marcelveldt in #8065)
- MusicCast: don't show the previous track's info while on an input like TV (by @fmunkes in #8067)
- Fix Sendspin player takeover for legacy clients with a lowercase MAC id (by @MarvinSchenkel in #8073)
- Fix Apple Music start delay that grows with track length (by @MarvinSchenkel in #8099)
- Check a radio station again after its address could not be reached (by @OzGav in #8100)
- Fix playback stopping when the next track changes right after a track starts (by @maximmaxim345 in #8101)
- Stop an AirPlay play echo during group setup from resuming the old queue (by @MarvinSchenkel in #8103)
- Let Cast speakers in a Sendspin group play short sounds from the start (by @marcelveldt in #8119)
- Fix Spotify Connect hanging after a stop with go-librespot (by @marcelveldt in #8127)
- Fix Spotify Connect staying silent when playback starts outside the Spotify app (by @marcelveldt in #8129)
- Keep syncing YouTube Music tracks when an upload can't be resolved (by @chrisuthe in #8130)
- Keep yt-dlp up to date for YouTube Music (by @MarvinSchenkel in #8137)
- Fix short audio gaps in live inputs when the server briefly stalls (by @MarvinSchenkel in #8138)
- Keep WiiM and Bose SoundTouch speakers at their own volume when AirPlay starts (by @marcelveldt in #8176)
- Bump `aiosendspin` to 11.0.0 to fix silent line-in from idle Sendspin devices (by @maximmaxim345 in #8184)
- Play podcast episodes from Spotify playlists instead of failing on them as tracks (by @joepadmiraal in #8188)

##### 🧰 Maintenance and dependency bumps

- Keep the control connection to HomePods and Apple TVs open (by @marcelveldt in #8145)
- Remove CodSpeed benchmarks (by @MarvinSchenkel in #8146)
- Update airplay-cli to v0.5.19 (by @musicassistant-bot[bot] in #8200)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @chrisuthe, @fmunkes, @jdaberkow, @joepadmiraal, @marcelveldt, @maximmaxim345, @zackwag

## 2.10.13-upnext.1

Built from [Music Assistant 2.10.13](https://github.com/music-assistant/server/releases/tag/2.10.13), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.13

#### 📦 Stable Release

_Changes since [2.10.12](https://github.com/music-assistant/server/releases/tag/2.10.12)_

##### 🚀 Features and enhancements

- Explain in the log why the Sendspin Cast bridge is skipped for unsupported devices (by @MarvinSchenkel in #7775)

##### 🐛 Bugfixes

- Fix AirPlay 1 speakers staying silent after a live input restarts (by @devon3000 in #6819)
- Keep album artwork on AirPlay when the next track shares the cover (by @MarvinSchenkel in #6912)
- Close the first-time setup 15 minutes after the server starts (by @chrisuthe in #7410)
- Fix ARD Sounds account login and sync subscriptions and progress (by @meiser79 in #7645)
- Fix removing several players from a Squeezelite group at once (by @marcelveldt in #7666)
- Keep the album cover on an Apple TV across tracks of the same album (airplay-cli v0.5.14) (by @musicassistant-bot[bot] in #7699)
- Reset repeat mode when entering dynamic mode (by @willowkap in #7754)
- Harden return URL validation and handle IdP errors at the auth callback (by @apophisnow in #7759)
- Accept ReplayGain gain tags without a space before dB (by @OzGav in #7767)
- Play gPodder and iTunes Podcasts episodes whose guid and stream url contain a space (by @fmunkes in #7768)
- Start fully played podcast episodes and audiobooks from the beginning (by @MarvinSchenkel in #7772)
- Fix tracks greyed out in a saved playlist when users share a provider type (by @MarvinSchenkel in #7774)
- Fix hi-res playback failing on gen 1 HEOS speakers (by @MarvinSchenkel in #7776)
- Delete only playlist art inside the provider's images folder (by @MarvinSchenkel in #7781)
- Fix Snapcast restoring a missing 'default' stream after an announcement (by @MarvinSchenkel in #7784)
- Fix sign-in being blocked by Cloudflare for Tailscale and CGNAT addresses (by @MarvinSchenkel in #7791)
- Don't quit Cast sessions that Music Assistant didn't start (by @benjamin-m-holden in #7811)
- Fix Smart Fades not recovering when its model download fails (by @OzGav in #7823)
- Ask to save the SSL certificate and key before Verify (by @MarvinSchenkel in #7832)
- Keep a muted WiiM speaker muted when its volume changes (by @MarvinSchenkel in #7834)
- Keep DLNA players available after a failed event subscription renewal (by @MarvinSchenkel in #7846)
- Fix the album cover on an Apple TV, Shairport Sync pause and seek, and HomePod group drift (airplay-cli v0.5.15) (by @musicassistant-bot[bot] in #7850)
- Hide provider tokens in the failed image fetch warning (by @MarvinSchenkel in #7855)
- Restart playback where it was when a speaker loses its stream connection (by @marcelveldt in #7878)
- Keep the queue on the new track after Next while the player still reports the old stream (by @MarvinSchenkel in #7955)
- Keep the duplicate album check from freezing a library with many same-title albums (by @MarvinSchenkel in #7956)
- Show a connection error instead of "no libraries" when Plex setup cannot reach the server (by @MarvinSchenkel in #7957)

##### 🎨 Frontend Changes

- Fix the volume slider ignoring the mouse on touchscreen PCs (by @MarvinSchenkel in [#3242](https://github.com/music-assistant/frontend/pull/3242))

##### Other Changes

- Use MP3 by default for most Google Cast speakers to prevent dropouts (by @marcelveldt in #8014)
- Show at most 100 releases of an artist on a music service (by @marcelveldt in #8018)

##### 🧰 Maintenance and dependency bumps

- Stop repeated AirPlay Docker address warnings in the log (by @OzGav in #7829)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @apophisnow, @benjamin-m-holden, @chrisuthe, @devon3000, @fmunkes, @marcelveldt, @meiser79, @willowkap

## 2.10.12-upnext.1

Built from [Music Assistant 2.10.12](https://github.com/music-assistant/server/releases/tag/2.10.12), with these patches applied:

- **server** — diff --git a/music_assistant/providers/pocketcasts/__init__.py b/music_assistant/providers/pocketcasts/__init__.py
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.12

#### 📦 Stable Release

**Why this extra release?** Music Assistant was sending more requests to music services than needed, which made playback slow or unreliable, with Spotify in particular. This release brings those requests back down. It also fixes several AirPlay problems: pairing on OS 27.2 and silent HomePod mini 2 and Shairport Sync speakers. Updating is recommended for everyone who uses Spotify or AirPlay.

_Changes since [2.10.11](https://github.com/music-assistant/server/releases/tag/2.10.11)_

##### 🐛 Bugfixes

- Reject control characters in concat file lists (by @chrisuthe in #7412)
- Strip control characters from AirPlay now-playing metadata (by @chrisuthe in #7413)
- Fix AirPlay group members drifting apart after a corrected cold start (by @cTopher in #7503)
- Bound ffprobe/ffmpeg tag probes with a timeout (by @OzGav in #7584)
- Keep playback within the request limits of music services (by @marcelveldt in #7599)
- Give up on a play request that takes longer than a minute (by @marcelveldt in #7601)
- Stop artists from fetching their whole catalogue when played or opened (by @marcelveldt in #7602)
- Fix silent HomePod mini 2 and failing AirPlay group starts (airplay-cli v0.5.10) (by @musicassistant-bot[bot] in #7615)
- Fix AirPlay pairing with Apple TV and HomeView on OS 27.2 (by @marcelveldt in #7632)
- Fix AirPlay pairing on OS 27.2 and show HomePod controls in the Home app (airplay-cli v0.5.11) (by @musicassistant-bot[bot] in #7633)
- Fix silent AirPlay 2 playback on Shairport Sync receivers (by @marcelveldt in #7662)
- Fix silent Shairport Sync speakers after the first AirPlay 2 stream (airplay-cli v0.5.12) (by @musicassistant-bot[bot] in #7668)

##### 🎨 Frontend Changes

- Show an artist's top tracks on the party guest page when the service lists no artist tracks (by @marcelveldt in [#3168](https://github.com/music-assistant/frontend/pull/3168))

##### 🧰 Maintenance and dependency bumps

- Stop playback from requesting music services that asked us to wait (by @marcelveldt in #7600)
- Stop a whole library folder from being played in one go (by @marcelveldt in #7604)
- Fix music files failing to import while the server is busy (by @marcelveldt in #7660)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@OzGav, @cTopher, @chrisuthe, @marcelveldt

## 2.10.10-upnext.1

Built from [Music Assistant 2.10.10](https://github.com/music-assistant/server/releases/tag/2.10.10), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

## 2.10.9-upnext.1

Built from [Music Assistant 2.10.9](https://github.com/music-assistant/server/releases/tag/2.10.9), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.9

#### 📦 Stable Release

_Changes since [2.10.8](https://github.com/music-assistant/server/releases/tag/2.10.8)_

##### 🚀 Features and enhancements

- Auto pair Sendspin clients through Home Assistant (by @arturpragacz in #7181)

##### 🐛 Bugfixes

- Don't fail HEOS setup when one device's inputs can't be browsed (by @OzGav in #7114)
- Keep a track's length after its queue moves to another player (by @Simanias in #7136)
- Keep a Universal Player's id when a stale native player claims its protocol (by @MarvinSchenkel in #7156)
- Stop pushing metadata to legacy AirPlay receivers that advertise none (by @OzGav in #7168)
- Report no song position for a stream that gives its song's duration but no position (by @culmat in #7187)
- Show the station image when a Live365 station has no track cover (by @OzGav in #7188)
- Chromecast: offer a cast app the controls it can take (by @Simanias in #7196)
- Skip sonic analysis for audiobooks, podcasts and radio (by @OzGav in #7199)
- Fix Qobuz performer names, paging and artists known only by name (by @OzGav in #7211)
- Fix adding library audiobooks to builtin playlists (by @fmunkes in #7241)
- Fix Spotify on Soloist stopping the queue at the end of every track (by @MarvinSchenkel in #7244)
- Pick the Cast HTTP profile default per receiver model (by @MarvinSchenkel in #7245)
- Fix disconnected players showing as available and playing (by @MarvinSchenkel in #7249)
- Fix Snapcast queue not advancing to the next track (by @MarvinSchenkel in #7250)
- Fix Snapcast skipping music during an announcement (by @MarvinSchenkel in #7252)
- Fix Snapcast cutting off the end of short announcements (by @MarvinSchenkel in #7253)
- Fix Snapcast playing old audio when replaying after a stop (by @MarvinSchenkel in #7254)
- Fix a restarted Squeezelite group member staying silent (by @MarvinSchenkel in #7264)
- Stop showing a disconnected player's queue as playing (by @MarvinSchenkel in #7265)
- Fix WiiM position not updating for up to 30 s after playback starts (by @MarvinSchenkel in #7266)
- Fix Snapcast playing the old track for seconds after next (by @MarvinSchenkel in #7269)
- Fix Snapcast elapsed time after a native announcement (by @MarvinSchenkel in #7275)
- Fix Squeezelite group skipping the playing track after an announcement on a member (by @MarvinSchenkel in #7276)
- Fix resume restarting the track after a longer pause on players without native pause (by @MarvinSchenkel in #7277)
- Fix squeezelite position jumping ahead after resume or seek (by @MarvinSchenkel in #7280)
- Stop the Snapcast queue when its player goes unavailable (by @MarvinSchenkel in #7284)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @Simanias, @arturpragacz, @culmat, @fmunkes

## 2.10.8-upnext.1

Built from [Music Assistant 2.10.8](https://github.com/music-assistant/server/releases/tag/2.10.8), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — A provider's new artwork replaces the artwork it gave before
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.8

#### 📦 Stable Release

_Changes since [2.10.7](https://github.com/music-assistant/server/releases/tag/2.10.7)_

##### 🐛 Bugfixes

- Release sync group members when an idle group dissolves (by @smellybellyy in #7008)
- Keep the queue position when a stopped player reports a new position (by @MarvinSchenkel in #7022)
- Fix QueueEmpty error when ungrouping a group leader with DSP enabled (by @MarvinSchenkel in #7035)
- Fix DSD in WavPack failing analysis due to wrong PCM size (by @MarvinSchenkel in #7041)
- Launch the Sendspin Cast app before the stream starts (by @Simanias in #7074)
- Limit Tidal to one concurrent stream per account (by @jozefKruszynski in #7082)
- Only count album artists of albums in the library (by @OzGav in #7088)
- Fix track numbers on multi-disc Tidal albums (by @OzGav in #7090)
- Fix Genius returning lyrics of the wrong song (by @MarvinSchenkel in #7094)
- Fix featured artists showing as album artists for Emby (by @MarvinSchenkel in #7095)
- Fix autoplay queueing the same tracks repeatedly (by @MarvinSchenkel in #7096)
- Keep the Spotify account when reconfiguring during a rate limit (by @MarvinSchenkel in #7098)
- Report playlist items that could not be added (by @MarvinSchenkel in #7099)
- Keep AirPlay receivers that share one IP on their own Universal Player (by @MarvinSchenkel in #7100)
- Fix local files album artist fallback for album folders in the share root (by @MarvinSchenkel in #7102)
- Bump `aiosendspin` to 10.2.1 to fix Opus stutter on ESP32 ESPHome speakers (by @maximmaxim345 in #7105)
- Keep a provider's progress sync on its own account (by @fmunkes in #7106)
- Pausing Spotify on the Soloist engine from the Spotify app no longer skips the track (by @MarvinSchenkel in #7117)
- Fix ARD Audiothek account login (by @MarvinSchenkel in #7118)
- Fix newer Google Cast speakers stopping after about 24 MiB (by @MarvinSchenkel in #7120)
- Start a transferred queue at the source's position (by @mnestrud in #7123)
- Fix Home Assistant plugin not recovering after a setup timeout (by @MarvinSchenkel in #7131)
- Fix flow streams holding back FLAC audio on quiet passages (by @MarvinSchenkel in #7132)
- Fix web players showing up in Home Assistant while not exposed (by @MarvinSchenkel in #7145)
- Keep a WiiM seek from moving the queue to the end of the item (by @MarvinSchenkel in #7149)
- Fix YouTube Music album links without a playlist ID (by @jetersen in #7158)
- Fix Apple Music failing to load with an expired stored app token (by @MarvinSchenkel in #7165)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @Simanias, @fmunkes, @jetersen, @jozefKruszynski, @maximmaxim345, @mnestrud, @smellybellyy

## 2.10.7-upnext.4

Built from [Music Assistant 2.10.7](https://github.com/music-assistant/server/releases/tag/2.10.7), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Read the decoded stream format from lighter stream records
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.7

#### 📦 Stable Release

_Changes since [2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6)_

##### 🚀 Features and enhancements

- List Sendspin line-ins on their own player (by @maximmaxim345 in #7059)

##### 🐛 Bugfixes

- Fix DLNA player showing up twice when the device advertises a relative presentation URL (by @MarvinSchenkel in #6597)
- Fix Spotify playlists missing from large libraries (by @MarvinSchenkel in #6613)
- Stop Plex Connect from logging unrelated items in the Plex history (by @MarvinSchenkel in #6705)
- Fix play doing nothing after the queue's current track was replaced (by @marcelveldt in #6796)
- Fix play reporting an empty queue when its position is past the last track (by @marcelveldt in #6800)
- Use the External URL for party and quiz QR codes (by @marcelveldt in #6812)
- Stop instead of pause while Music Assistant streams to a Bose SoundTouch speaker (by @fmunkes in #6821)
- Fix Home Assistant sign-in through the External URL or Remote Access (by @marcelveldt in #6826)
- Sonos: allow 24-bit playback on Play:1 and Connect (Gen 2) (by @orb9 in #6828)
- Show the podcast name as the artist for podcast episodes (by @OzGav in #6838)
- Stop Last.fm recommendations from re-searching music providers (by @Bazooper-blip in #6843)
- Stop Apple Music from sending item names to the API as ids (by @Bazooper-blip in #6844)
- Cut the Apple Music requests made per lookup and per Discover refresh (by @Bazooper-blip in #6845)
- Stop Apple Music from fetching the album again for its album tracks (by @Bazooper-blip in #6846)
- Fix Home Assistant sign-in from the mobile app through the External URL or Remote Access (by @marcelveldt in #6849)
- Fix MSX Bridge TVs going silent after the first track (by @marcelveldt in #6858)
- Release AirPlay speakers when a stream finishes instead of two minutes later (by @thatcoleyouknow in #6868)
- Push Sendspin progress when playback restarts on the same item (by @chrisuthe in #6900)
- Match play_media sort_by to the frontend's track sort (by @OzGav in #6906)
- Show the full episode description for podcast feeds (by @OzGav in #6908)
- Keep downloaded models in the Music Assistant cache dir (by @MarvinSchenkel in #6910)
- Show the custom Plex poster of a playlist instead of the generated grid (by @MarvinSchenkel in #6911)
- Report expired YouTube Music cookies instead of missing Premium (by @MarvinSchenkel in #6915)
- Fix the server running out of memory on large album covers (by @marcelveldt in #6919)
- Serve original-size JPEG artwork without re-encoding it (by @marcelveldt in #6920)
- Fix Sendspin players with DSP joining a group out of sync (by @maximmaxim345 in #6921)
- Fix Patreon podcast feeds blocked by a Cloudflare challenge (by @OzGav in #6922)
- Bump `aiosendspin` to 10.0.1 to fix audio gaps and sync drift (by @maximmaxim345 in #6923)
- Fix updated ESPHome Sendspin speakers reappearing as new players (by @maximmaxim345 in #6928)
- Fix a Spotify track stalling the queue when Soloist's sign-in fails (by @marcelveldt in #6930)
- Keep the queue going after an AI DJ clip (by @MarvinSchenkel in #6950)
- Fix a short dropout when a Sendspin player with DSP joins a group (by @maximmaxim345 in #6962)
- Fix more out-of-sync cases for Sendspin players with DSP (by @maximmaxim345 in #6965)
- Bump `aiosendspin` to 10.0.2 to fix slow reconnects of updated ESPHome speakers (by @maximmaxim345 in #6969)
- Fix AirPlay drifting out of sync with Sendspin players (by @maximmaxim345 in #6974)
- Soundcloud: play tracks only served as AAC (HLS) (by @BeeSouul in #6975)
- Skip album covers Tidal gives as artist pictures (by @OzGav in #6985)
- Sync the Apple Music library daily instead of every 12 hours (by @MarvinSchenkel in #6986)
- Cache the Apple Music song check of catalog-less library albums (by @MarvinSchenkel in #6987)
- Get Apple Music track sync relations from the library listing and count API requests (by @MarvinSchenkel in #6990)
- Fix YouTube Music podcast tasks failing on a podcast YouTube no longer serves (by @MarvinSchenkel in #6991)
- Reduce Apple Music rate limiting by sharing the catalog edge cache (by @MarvinSchenkel in #6992)
- Fix Apple Music asking to sign in again when the app token is rejected (by @MarvinSchenkel in #6995)
- Keep excluded genres off an item when the library syncs (by @OzGav in #7000)
- Let a universal player follow the name of its device (by @chrisuthe in #7010)
- Fix remote access retrying the signaling server every 10s when registration is refused (by @MarvinSchenkel in #7020)
- Name Sendspin inputs after their player (by @maximmaxim345 in #7023)
- Fix Sendspin pairing option missing after unpair (by @maximmaxim345 in #7027)
- Allow Sendspin sources to be used without pairing (by @maximmaxim345 in #7029)
- Keep the paused position in the Sendspin metadata (by @maximmaxim345 in #7030)
- Fix Sendspin progress jumping back to the track start (by @maximmaxim345 in #7033)
- Bump `aiosendspin` to 10.1.0 to fix Sendspin players disappearing with multiple servers (by @maximmaxim345 in #7034)
- Fail Sendspin over Cast at once when the receiver refuses the app (by @Simanias in #7037)
- Keep the Sonic Similarity index builds off the provider load path (by @chrisuthe in #7038)
- Stop a library reset from mixing up artist details (by @OzGav in #7052)
- Fix Tidal mixes missing beyond the first page of a module (by @jozefKruszynski in #7053)
- Resume Sendspin sources more reliably after a short network drop (by @maximmaxim345 in #7054)
- Fix Sendspin progress running ahead after pause and resume (by @maximmaxim345 in #7056)
- Allow playing a Sendspin input held by another server (by @maximmaxim345 in #7057)
- Fix a player showing the group's position after leaving it (by @maximmaxim345 in #7058)
- Allow setting up Sendspin devices with other servers on the network (by @maximmaxim345 in #7060)

##### 🎨 Frontend Changes

- Hide Home Assistant sign-in on Remote Access without an External URL ([#2951](https://github.com/music-assistant/frontend/pull/2951))
- Keep sidebar shortcuts tidied up after a provider is removed ([#2694](https://github.com/music-assistant/frontend/pull/2694))
- Fix saving a cleared optional number setting ([#2957](https://github.com/music-assistant/frontend/pull/2957))
- Show the right release year for tracks in time zones west of UTC ([#2697](https://github.com/music-assistant/frontend/pull/2697))
- Fix item menu not updating position correctly ([#2715](https://github.com/music-assistant/frontend/pull/2715))
- Fix player covering sidebar ([#2906](https://github.com/music-assistant/frontend/pull/2906))
- Allow selecting text in read-only config label fields ([#2717](https://github.com/music-assistant/frontend/pull/2717))
- Allow selecting and copying text in the setup wizard ([#2839](https://github.com/music-assistant/frontend/pull/2839))
- Fix inert z-index classes on dialogs, popovers and selects ([#2803](https://github.com/music-assistant/frontend/pull/2803))
- Avoid duplicate media titles in screen reader announcements ([#2759](https://github.com/music-assistant/frontend/pull/2759))
- Fix missing accessible label on player mute button ([#2761](https://github.com/music-assistant/frontend/pull/2761))
- Fix redundant mobile sidebar announcements ([#2754](https://github.com/music-assistant/frontend/pull/2754))
- Remember the web player volume between sessions ([#2900](https://github.com/music-assistant/frontend/pull/2900))
- Prevent audio session dropping when paused ([#2721](https://github.com/music-assistant/frontend/pull/2721))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>4 changes</summary>

- Hide passwords and tokens in the API message log (by @marcelveldt in #6829)
- Search music services one at a time when resolving Last.fm recommendations (by @marcelveldt in #6863)
- Update airplay-cli to v0.5.8 (by @musicassistant-bot[bot] in #6984)
- Log the user that requested playback at INFO level (by @teancom in #7018)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Bazooper-blip, @BeeSouul, @MarvinSchenkel, @OzGav, @Simanias, @chrisuthe, @fmunkes, @jozefKruszynski, @marcelveldt, @maximmaxim345, @orb9, @teancom, @thatcoleyouknow

## 2.10.7-upnext.3

Built from [Music Assistant 2.10.7](https://github.com/music-assistant/server/releases/tag/2.10.7), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Read a big playlist once per visit, not once per page
- **server** — Sleep timer: quiet re-check while paused, read the queue only
- **server** — Now-playing dashboard: watch the player it shows, not the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,
- **frontend** — Now-playing dashboard: one cover request, lyrics clock only
- **frontend** — Keep plain-text descriptions instead of re-parsing them on
- **frontend** — Jumped list: skip layout and paint of rows off screen

### Upstream release notes for 2.10.7

#### 📦 Stable Release

_Changes since [2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6)_

##### 🚀 Features and enhancements

- List Sendspin line-ins on their own player (by @maximmaxim345 in #7059)

##### 🐛 Bugfixes

- Fix DLNA player showing up twice when the device advertises a relative presentation URL (by @MarvinSchenkel in #6597)
- Fix Spotify playlists missing from large libraries (by @MarvinSchenkel in #6613)
- Stop Plex Connect from logging unrelated items in the Plex history (by @MarvinSchenkel in #6705)
- Fix play doing nothing after the queue's current track was replaced (by @marcelveldt in #6796)
- Fix play reporting an empty queue when its position is past the last track (by @marcelveldt in #6800)
- Use the External URL for party and quiz QR codes (by @marcelveldt in #6812)
- Stop instead of pause while Music Assistant streams to a Bose SoundTouch speaker (by @fmunkes in #6821)
- Fix Home Assistant sign-in through the External URL or Remote Access (by @marcelveldt in #6826)
- Sonos: allow 24-bit playback on Play:1 and Connect (Gen 2) (by @orb9 in #6828)
- Show the podcast name as the artist for podcast episodes (by @OzGav in #6838)
- Stop Last.fm recommendations from re-searching music providers (by @Bazooper-blip in #6843)
- Stop Apple Music from sending item names to the API as ids (by @Bazooper-blip in #6844)
- Cut the Apple Music requests made per lookup and per Discover refresh (by @Bazooper-blip in #6845)
- Stop Apple Music from fetching the album again for its album tracks (by @Bazooper-blip in #6846)
- Fix Home Assistant sign-in from the mobile app through the External URL or Remote Access (by @marcelveldt in #6849)
- Fix MSX Bridge TVs going silent after the first track (by @marcelveldt in #6858)
- Release AirPlay speakers when a stream finishes instead of two minutes later (by @thatcoleyouknow in #6868)
- Push Sendspin progress when playback restarts on the same item (by @chrisuthe in #6900)
- Match play_media sort_by to the frontend's track sort (by @OzGav in #6906)
- Show the full episode description for podcast feeds (by @OzGav in #6908)
- Keep downloaded models in the Music Assistant cache dir (by @MarvinSchenkel in #6910)
- Show the custom Plex poster of a playlist instead of the generated grid (by @MarvinSchenkel in #6911)
- Report expired YouTube Music cookies instead of missing Premium (by @MarvinSchenkel in #6915)
- Fix the server running out of memory on large album covers (by @marcelveldt in #6919)
- Serve original-size JPEG artwork without re-encoding it (by @marcelveldt in #6920)
- Fix Sendspin players with DSP joining a group out of sync (by @maximmaxim345 in #6921)
- Fix Patreon podcast feeds blocked by a Cloudflare challenge (by @OzGav in #6922)
- Bump `aiosendspin` to 10.0.1 to fix audio gaps and sync drift (by @maximmaxim345 in #6923)
- Fix updated ESPHome Sendspin speakers reappearing as new players (by @maximmaxim345 in #6928)
- Fix a Spotify track stalling the queue when Soloist's sign-in fails (by @marcelveldt in #6930)
- Keep the queue going after an AI DJ clip (by @MarvinSchenkel in #6950)
- Fix a short dropout when a Sendspin player with DSP joins a group (by @maximmaxim345 in #6962)
- Fix more out-of-sync cases for Sendspin players with DSP (by @maximmaxim345 in #6965)
- Bump `aiosendspin` to 10.0.2 to fix slow reconnects of updated ESPHome speakers (by @maximmaxim345 in #6969)
- Fix AirPlay drifting out of sync with Sendspin players (by @maximmaxim345 in #6974)
- Soundcloud: play tracks only served as AAC (HLS) (by @BeeSouul in #6975)
- Skip album covers Tidal gives as artist pictures (by @OzGav in #6985)
- Sync the Apple Music library daily instead of every 12 hours (by @MarvinSchenkel in #6986)
- Cache the Apple Music song check of catalog-less library albums (by @MarvinSchenkel in #6987)
- Get Apple Music track sync relations from the library listing and count API requests (by @MarvinSchenkel in #6990)
- Fix YouTube Music podcast tasks failing on a podcast YouTube no longer serves (by @MarvinSchenkel in #6991)
- Reduce Apple Music rate limiting by sharing the catalog edge cache (by @MarvinSchenkel in #6992)
- Fix Apple Music asking to sign in again when the app token is rejected (by @MarvinSchenkel in #6995)
- Keep excluded genres off an item when the library syncs (by @OzGav in #7000)
- Let a universal player follow the name of its device (by @chrisuthe in #7010)
- Fix remote access retrying the signaling server every 10s when registration is refused (by @MarvinSchenkel in #7020)
- Name Sendspin inputs after their player (by @maximmaxim345 in #7023)
- Fix Sendspin pairing option missing after unpair (by @maximmaxim345 in #7027)
- Allow Sendspin sources to be used without pairing (by @maximmaxim345 in #7029)
- Keep the paused position in the Sendspin metadata (by @maximmaxim345 in #7030)
- Fix Sendspin progress jumping back to the track start (by @maximmaxim345 in #7033)
- Bump `aiosendspin` to 10.1.0 to fix Sendspin players disappearing with multiple servers (by @maximmaxim345 in #7034)
- Fail Sendspin over Cast at once when the receiver refuses the app (by @Simanias in #7037)
- Keep the Sonic Similarity index builds off the provider load path (by @chrisuthe in #7038)
- Stop a library reset from mixing up artist details (by @OzGav in #7052)
- Fix Tidal mixes missing beyond the first page of a module (by @jozefKruszynski in #7053)
- Resume Sendspin sources more reliably after a short network drop (by @maximmaxim345 in #7054)
- Fix Sendspin progress running ahead after pause and resume (by @maximmaxim345 in #7056)
- Allow playing a Sendspin input held by another server (by @maximmaxim345 in #7057)
- Fix a player showing the group's position after leaving it (by @maximmaxim345 in #7058)
- Allow setting up Sendspin devices with other servers on the network (by @maximmaxim345 in #7060)

##### 🎨 Frontend Changes

- Hide Home Assistant sign-in on Remote Access without an External URL ([#2951](https://github.com/music-assistant/frontend/pull/2951))
- Keep sidebar shortcuts tidied up after a provider is removed ([#2694](https://github.com/music-assistant/frontend/pull/2694))
- Fix saving a cleared optional number setting ([#2957](https://github.com/music-assistant/frontend/pull/2957))
- Show the right release year for tracks in time zones west of UTC ([#2697](https://github.com/music-assistant/frontend/pull/2697))
- Fix item menu not updating position correctly ([#2715](https://github.com/music-assistant/frontend/pull/2715))
- Fix player covering sidebar ([#2906](https://github.com/music-assistant/frontend/pull/2906))
- Allow selecting text in read-only config label fields ([#2717](https://github.com/music-assistant/frontend/pull/2717))
- Allow selecting and copying text in the setup wizard ([#2839](https://github.com/music-assistant/frontend/pull/2839))
- Fix inert z-index classes on dialogs, popovers and selects ([#2803](https://github.com/music-assistant/frontend/pull/2803))
- Avoid duplicate media titles in screen reader announcements ([#2759](https://github.com/music-assistant/frontend/pull/2759))
- Fix missing accessible label on player mute button ([#2761](https://github.com/music-assistant/frontend/pull/2761))
- Fix redundant mobile sidebar announcements ([#2754](https://github.com/music-assistant/frontend/pull/2754))
- Remember the web player volume between sessions ([#2900](https://github.com/music-assistant/frontend/pull/2900))
- Prevent audio session dropping when paused ([#2721](https://github.com/music-assistant/frontend/pull/2721))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>4 changes</summary>

- Hide passwords and tokens in the API message log (by @marcelveldt in #6829)
- Search music services one at a time when resolving Last.fm recommendations (by @marcelveldt in #6863)
- Update airplay-cli to v0.5.8 (by @musicassistant-bot[bot] in #6984)
- Log the user that requested playback at INFO level (by @teancom in #7018)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Bazooper-blip, @BeeSouul, @MarvinSchenkel, @OzGav, @Simanias, @chrisuthe, @fmunkes, @jozefKruszynski, @marcelveldt, @maximmaxim345, @orb9, @teancom, @thatcoleyouknow

## 2.10.7-upnext.2

Built from [Music Assistant 2.10.7](https://github.com/music-assistant/server/releases/tag/2.10.7), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Sleep timer: stop at the end of a track, an album or a
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album
- **frontend** — Sleep timer menu: end of track or chapter, end of album,

### Upstream release notes for 2.10.7

#### 📦 Stable Release

_Changes since [2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6)_

##### 🚀 Features and enhancements

- List Sendspin line-ins on their own player (by @maximmaxim345 in #7059)

##### 🐛 Bugfixes

- Fix DLNA player showing up twice when the device advertises a relative presentation URL (by @MarvinSchenkel in #6597)
- Fix Spotify playlists missing from large libraries (by @MarvinSchenkel in #6613)
- Stop Plex Connect from logging unrelated items in the Plex history (by @MarvinSchenkel in #6705)
- Fix play doing nothing after the queue's current track was replaced (by @marcelveldt in #6796)
- Fix play reporting an empty queue when its position is past the last track (by @marcelveldt in #6800)
- Use the External URL for party and quiz QR codes (by @marcelveldt in #6812)
- Stop instead of pause while Music Assistant streams to a Bose SoundTouch speaker (by @fmunkes in #6821)
- Fix Home Assistant sign-in through the External URL or Remote Access (by @marcelveldt in #6826)
- Sonos: allow 24-bit playback on Play:1 and Connect (Gen 2) (by @orb9 in #6828)
- Show the podcast name as the artist for podcast episodes (by @OzGav in #6838)
- Stop Last.fm recommendations from re-searching music providers (by @Bazooper-blip in #6843)
- Stop Apple Music from sending item names to the API as ids (by @Bazooper-blip in #6844)
- Cut the Apple Music requests made per lookup and per Discover refresh (by @Bazooper-blip in #6845)
- Stop Apple Music from fetching the album again for its album tracks (by @Bazooper-blip in #6846)
- Fix Home Assistant sign-in from the mobile app through the External URL or Remote Access (by @marcelveldt in #6849)
- Fix MSX Bridge TVs going silent after the first track (by @marcelveldt in #6858)
- Release AirPlay speakers when a stream finishes instead of two minutes later (by @thatcoleyouknow in #6868)
- Push Sendspin progress when playback restarts on the same item (by @chrisuthe in #6900)
- Match play_media sort_by to the frontend's track sort (by @OzGav in #6906)
- Show the full episode description for podcast feeds (by @OzGav in #6908)
- Keep downloaded models in the Music Assistant cache dir (by @MarvinSchenkel in #6910)
- Show the custom Plex poster of a playlist instead of the generated grid (by @MarvinSchenkel in #6911)
- Report expired YouTube Music cookies instead of missing Premium (by @MarvinSchenkel in #6915)
- Fix the server running out of memory on large album covers (by @marcelveldt in #6919)
- Serve original-size JPEG artwork without re-encoding it (by @marcelveldt in #6920)
- Fix Sendspin players with DSP joining a group out of sync (by @maximmaxim345 in #6921)
- Fix Patreon podcast feeds blocked by a Cloudflare challenge (by @OzGav in #6922)
- Bump `aiosendspin` to 10.0.1 to fix audio gaps and sync drift (by @maximmaxim345 in #6923)
- Fix updated ESPHome Sendspin speakers reappearing as new players (by @maximmaxim345 in #6928)
- Fix a Spotify track stalling the queue when Soloist's sign-in fails (by @marcelveldt in #6930)
- Keep the queue going after an AI DJ clip (by @MarvinSchenkel in #6950)
- Fix a short dropout when a Sendspin player with DSP joins a group (by @maximmaxim345 in #6962)
- Fix more out-of-sync cases for Sendspin players with DSP (by @maximmaxim345 in #6965)
- Bump `aiosendspin` to 10.0.2 to fix slow reconnects of updated ESPHome speakers (by @maximmaxim345 in #6969)
- Fix AirPlay drifting out of sync with Sendspin players (by @maximmaxim345 in #6974)
- Soundcloud: play tracks only served as AAC (HLS) (by @BeeSouul in #6975)
- Skip album covers Tidal gives as artist pictures (by @OzGav in #6985)
- Sync the Apple Music library daily instead of every 12 hours (by @MarvinSchenkel in #6986)
- Cache the Apple Music song check of catalog-less library albums (by @MarvinSchenkel in #6987)
- Get Apple Music track sync relations from the library listing and count API requests (by @MarvinSchenkel in #6990)
- Fix YouTube Music podcast tasks failing on a podcast YouTube no longer serves (by @MarvinSchenkel in #6991)
- Reduce Apple Music rate limiting by sharing the catalog edge cache (by @MarvinSchenkel in #6992)
- Fix Apple Music asking to sign in again when the app token is rejected (by @MarvinSchenkel in #6995)
- Keep excluded genres off an item when the library syncs (by @OzGav in #7000)
- Let a universal player follow the name of its device (by @chrisuthe in #7010)
- Fix remote access retrying the signaling server every 10s when registration is refused (by @MarvinSchenkel in #7020)
- Name Sendspin inputs after their player (by @maximmaxim345 in #7023)
- Fix Sendspin pairing option missing after unpair (by @maximmaxim345 in #7027)
- Allow Sendspin sources to be used without pairing (by @maximmaxim345 in #7029)
- Keep the paused position in the Sendspin metadata (by @maximmaxim345 in #7030)
- Fix Sendspin progress jumping back to the track start (by @maximmaxim345 in #7033)
- Bump `aiosendspin` to 10.1.0 to fix Sendspin players disappearing with multiple servers (by @maximmaxim345 in #7034)
- Fail Sendspin over Cast at once when the receiver refuses the app (by @Simanias in #7037)
- Keep the Sonic Similarity index builds off the provider load path (by @chrisuthe in #7038)
- Stop a library reset from mixing up artist details (by @OzGav in #7052)
- Fix Tidal mixes missing beyond the first page of a module (by @jozefKruszynski in #7053)
- Resume Sendspin sources more reliably after a short network drop (by @maximmaxim345 in #7054)
- Fix Sendspin progress running ahead after pause and resume (by @maximmaxim345 in #7056)
- Allow playing a Sendspin input held by another server (by @maximmaxim345 in #7057)
- Fix a player showing the group's position after leaving it (by @maximmaxim345 in #7058)
- Allow setting up Sendspin devices with other servers on the network (by @maximmaxim345 in #7060)

##### 🎨 Frontend Changes

- Hide Home Assistant sign-in on Remote Access without an External URL ([#2951](https://github.com/music-assistant/frontend/pull/2951))
- Keep sidebar shortcuts tidied up after a provider is removed ([#2694](https://github.com/music-assistant/frontend/pull/2694))
- Fix saving a cleared optional number setting ([#2957](https://github.com/music-assistant/frontend/pull/2957))
- Show the right release year for tracks in time zones west of UTC ([#2697](https://github.com/music-assistant/frontend/pull/2697))
- Fix item menu not updating position correctly ([#2715](https://github.com/music-assistant/frontend/pull/2715))
- Fix player covering sidebar ([#2906](https://github.com/music-assistant/frontend/pull/2906))
- Allow selecting text in read-only config label fields ([#2717](https://github.com/music-assistant/frontend/pull/2717))
- Allow selecting and copying text in the setup wizard ([#2839](https://github.com/music-assistant/frontend/pull/2839))
- Fix inert z-index classes on dialogs, popovers and selects ([#2803](https://github.com/music-assistant/frontend/pull/2803))
- Avoid duplicate media titles in screen reader announcements ([#2759](https://github.com/music-assistant/frontend/pull/2759))
- Fix missing accessible label on player mute button ([#2761](https://github.com/music-assistant/frontend/pull/2761))
- Fix redundant mobile sidebar announcements ([#2754](https://github.com/music-assistant/frontend/pull/2754))
- Remember the web player volume between sessions ([#2900](https://github.com/music-assistant/frontend/pull/2900))
- Prevent audio session dropping when paused ([#2721](https://github.com/music-assistant/frontend/pull/2721))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>4 changes</summary>

- Hide passwords and tokens in the API message log (by @marcelveldt in #6829)
- Search music services one at a time when resolving Last.fm recommendations (by @marcelveldt in #6863)
- Update airplay-cli to v0.5.8 (by @musicassistant-bot[bot] in #6984)
- Log the user that requested playback at INFO level (by @teancom in #7018)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Bazooper-blip, @BeeSouul, @MarvinSchenkel, @OzGav, @Simanias, @chrisuthe, @fmunkes, @jozefKruszynski, @marcelveldt, @maximmaxim345, @orb9, @teancom, @thatcoleyouknow

## 2.10.7-upnext.1

Built from [Music Assistant 2.10.7](https://github.com/music-assistant/server/releases/tag/2.10.7), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album

### Upstream release notes for 2.10.7

#### 📦 Stable Release

_Changes since [2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6)_

##### 🚀 Features and enhancements

- List Sendspin line-ins on their own player (by @maximmaxim345 in #7059)

##### 🐛 Bugfixes

- Fix DLNA player showing up twice when the device advertises a relative presentation URL (by @MarvinSchenkel in #6597)
- Fix Spotify playlists missing from large libraries (by @MarvinSchenkel in #6613)
- Stop Plex Connect from logging unrelated items in the Plex history (by @MarvinSchenkel in #6705)
- Fix play doing nothing after the queue's current track was replaced (by @marcelveldt in #6796)
- Fix play reporting an empty queue when its position is past the last track (by @marcelveldt in #6800)
- Use the External URL for party and quiz QR codes (by @marcelveldt in #6812)
- Stop instead of pause while Music Assistant streams to a Bose SoundTouch speaker (by @fmunkes in #6821)
- Fix Home Assistant sign-in through the External URL or Remote Access (by @marcelveldt in #6826)
- Sonos: allow 24-bit playback on Play:1 and Connect (Gen 2) (by @orb9 in #6828)
- Show the podcast name as the artist for podcast episodes (by @OzGav in #6838)
- Stop Last.fm recommendations from re-searching music providers (by @Bazooper-blip in #6843)
- Stop Apple Music from sending item names to the API as ids (by @Bazooper-blip in #6844)
- Cut the Apple Music requests made per lookup and per Discover refresh (by @Bazooper-blip in #6845)
- Stop Apple Music from fetching the album again for its album tracks (by @Bazooper-blip in #6846)
- Fix Home Assistant sign-in from the mobile app through the External URL or Remote Access (by @marcelveldt in #6849)
- Fix MSX Bridge TVs going silent after the first track (by @marcelveldt in #6858)
- Release AirPlay speakers when a stream finishes instead of two minutes later (by @thatcoleyouknow in #6868)
- Push Sendspin progress when playback restarts on the same item (by @chrisuthe in #6900)
- Match play_media sort_by to the frontend's track sort (by @OzGav in #6906)
- Show the full episode description for podcast feeds (by @OzGav in #6908)
- Keep downloaded models in the Music Assistant cache dir (by @MarvinSchenkel in #6910)
- Show the custom Plex poster of a playlist instead of the generated grid (by @MarvinSchenkel in #6911)
- Report expired YouTube Music cookies instead of missing Premium (by @MarvinSchenkel in #6915)
- Fix the server running out of memory on large album covers (by @marcelveldt in #6919)
- Serve original-size JPEG artwork without re-encoding it (by @marcelveldt in #6920)
- Fix Sendspin players with DSP joining a group out of sync (by @maximmaxim345 in #6921)
- Fix Patreon podcast feeds blocked by a Cloudflare challenge (by @OzGav in #6922)
- Bump `aiosendspin` to 10.0.1 to fix audio gaps and sync drift (by @maximmaxim345 in #6923)
- Fix updated ESPHome Sendspin speakers reappearing as new players (by @maximmaxim345 in #6928)
- Fix a Spotify track stalling the queue when Soloist's sign-in fails (by @marcelveldt in #6930)
- Keep the queue going after an AI DJ clip (by @MarvinSchenkel in #6950)
- Fix a short dropout when a Sendspin player with DSP joins a group (by @maximmaxim345 in #6962)
- Fix more out-of-sync cases for Sendspin players with DSP (by @maximmaxim345 in #6965)
- Bump `aiosendspin` to 10.0.2 to fix slow reconnects of updated ESPHome speakers (by @maximmaxim345 in #6969)
- Fix AirPlay drifting out of sync with Sendspin players (by @maximmaxim345 in #6974)
- Soundcloud: play tracks only served as AAC (HLS) (by @BeeSouul in #6975)
- Skip album covers Tidal gives as artist pictures (by @OzGav in #6985)
- Sync the Apple Music library daily instead of every 12 hours (by @MarvinSchenkel in #6986)
- Cache the Apple Music song check of catalog-less library albums (by @MarvinSchenkel in #6987)
- Get Apple Music track sync relations from the library listing and count API requests (by @MarvinSchenkel in #6990)
- Fix YouTube Music podcast tasks failing on a podcast YouTube no longer serves (by @MarvinSchenkel in #6991)
- Reduce Apple Music rate limiting by sharing the catalog edge cache (by @MarvinSchenkel in #6992)
- Fix Apple Music asking to sign in again when the app token is rejected (by @MarvinSchenkel in #6995)
- Keep excluded genres off an item when the library syncs (by @OzGav in #7000)
- Let a universal player follow the name of its device (by @chrisuthe in #7010)
- Fix remote access retrying the signaling server every 10s when registration is refused (by @MarvinSchenkel in #7020)
- Name Sendspin inputs after their player (by @maximmaxim345 in #7023)
- Fix Sendspin pairing option missing after unpair (by @maximmaxim345 in #7027)
- Allow Sendspin sources to be used without pairing (by @maximmaxim345 in #7029)
- Keep the paused position in the Sendspin metadata (by @maximmaxim345 in #7030)
- Fix Sendspin progress jumping back to the track start (by @maximmaxim345 in #7033)
- Bump `aiosendspin` to 10.1.0 to fix Sendspin players disappearing with multiple servers (by @maximmaxim345 in #7034)
- Fail Sendspin over Cast at once when the receiver refuses the app (by @Simanias in #7037)
- Keep the Sonic Similarity index builds off the provider load path (by @chrisuthe in #7038)
- Stop a library reset from mixing up artist details (by @OzGav in #7052)
- Fix Tidal mixes missing beyond the first page of a module (by @jozefKruszynski in #7053)
- Resume Sendspin sources more reliably after a short network drop (by @maximmaxim345 in #7054)
- Fix Sendspin progress running ahead after pause and resume (by @maximmaxim345 in #7056)
- Allow playing a Sendspin input held by another server (by @maximmaxim345 in #7057)
- Fix a player showing the group's position after leaving it (by @maximmaxim345 in #7058)
- Allow setting up Sendspin devices with other servers on the network (by @maximmaxim345 in #7060)

##### 🎨 Frontend Changes

- Hide Home Assistant sign-in on Remote Access without an External URL ([#2951](https://github.com/music-assistant/frontend/pull/2951))
- Keep sidebar shortcuts tidied up after a provider is removed ([#2694](https://github.com/music-assistant/frontend/pull/2694))
- Fix saving a cleared optional number setting ([#2957](https://github.com/music-assistant/frontend/pull/2957))
- Show the right release year for tracks in time zones west of UTC ([#2697](https://github.com/music-assistant/frontend/pull/2697))
- Fix item menu not updating position correctly ([#2715](https://github.com/music-assistant/frontend/pull/2715))
- Fix player covering sidebar ([#2906](https://github.com/music-assistant/frontend/pull/2906))
- Allow selecting text in read-only config label fields ([#2717](https://github.com/music-assistant/frontend/pull/2717))
- Allow selecting and copying text in the setup wizard ([#2839](https://github.com/music-assistant/frontend/pull/2839))
- Fix inert z-index classes on dialogs, popovers and selects ([#2803](https://github.com/music-assistant/frontend/pull/2803))
- Avoid duplicate media titles in screen reader announcements ([#2759](https://github.com/music-assistant/frontend/pull/2759))
- Fix missing accessible label on player mute button ([#2761](https://github.com/music-assistant/frontend/pull/2761))
- Fix redundant mobile sidebar announcements ([#2754](https://github.com/music-assistant/frontend/pull/2754))
- Remember the web player volume between sessions ([#2900](https://github.com/music-assistant/frontend/pull/2900))
- Prevent audio session dropping when paused ([#2721](https://github.com/music-assistant/frontend/pull/2721))

##### 🧰 Maintenance and dependency bumps

<details>
<summary>4 changes</summary>

- Hide passwords and tokens in the API message log (by @marcelveldt in #6829)
- Search music services one at a time when resolving Last.fm recommendations (by @marcelveldt in #6863)
- Update airplay-cli to v0.5.8 (by @musicassistant-bot[bot] in #6984)
- Log the user that requested playback at INFO level (by @teancom in #7018)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Bazooper-blip, @BeeSouul, @MarvinSchenkel, @OzGav, @Simanias, @chrisuthe, @fmunkes, @jozefKruszynski, @marcelveldt, @maximmaxim345, @orb9, @teancom, @thatcoleyouknow

## 2.10.6-upnext.9

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Close a now-playing dashboard that stays open beside idle
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.6-upnext.8

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Jump by artist or album in a playlist sorted that way
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new
- **frontend** — A-Z strip on a playlist sorted by artist or album

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.6-upnext.7

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,
- **frontend** — Now-playing dashboard: full-height portrait, sharp art, new

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.6-upnext.6

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Send the stream format and the artist image with the
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order
- **frontend** — Now-playing dashboard: artist portrait, bigger artwork,

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.6-upnext.5

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Log a long silence from the Spotify Soloist capture
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.6-upnext.4

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Count a playlist's items for a numbered jump strip
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing
- **frontend** — Numbered jump strip for long playlists in their own order

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.6-upnext.3

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Test the first-letter jump on the playlists listing
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip
- **frontend** — Show the A-Z strip on the playlists listing

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.6-upnext.2

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Let loudness analysis be disabled
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.6-upnext.1

Built from [Music Assistant 2.10.6](https://github.com/music-assistant/server/releases/tag/2.10.6), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip

### Upstream release notes for 2.10.6

#### 📦 Stable Release

_Changes since [2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5)_

##### 🚀 Features and enhancements

- Run manually triggered tasks next in the background task queue (by @OzGav in #6764)

##### 🐛 Bugfixes

- Fix queue stalling after one track when current item is briefly unset (by @bcl79 in #6110)
- Pause, resume and skip Spotify Connect on DLNA speakers (by @MarvinSchenkel in #6609)
- Keep HEOS players playing while they restart on a new stream (by @MarvinSchenkel in #6611)
- Fix parsing of artists in YouTube Music recommendations (by @NasaGeek in #6677)
- Pick provider mappings by availability and priority in _select_provider_id (stable) (by @OzGav in #6679)
- Stop placeholder ISRCs from merging unrelated tracks (by @OzGav in #6691)
- Keep the last played position when a player pauses (by @fmunkes in #6693)
- Stop Apple Music from adding empty duplicates of albums that lack a catalog link (by @MarvinSchenkel in #6702)
- Fix sync group picking a lights-only member as leader (by @MarvinSchenkel in #6707)
- Play Sendspin audio at the music's own sample rate (by @marcelveldt in #6709)
- Drop thumbnails from YouTube Music less frequently (by @NasaGeek in #6721)
- Keep favorite tracks of multiple Tidal accounts apart in the library (by @MarvinSchenkel in #6726)
- Fix audiobooks not starting when resuming deep into a long mp3 (by @MarvinSchenkel in #6727)
- Fix personalized NetEase endpoints returning wrong data on some NCM API backends (by @Kiranwin in #6730)
- Revoke guest access when the party or music quiz plugin is disabled (by @MarvinSchenkel in #6747)
- Bind the playlog lookup parameters (by @MarvinSchenkel in #6751)
- Deezer: Fix Family profiles showing the admin's library (by @jdaberkow in #6753)
- Refuse CIFS usernames and shares that would add mount options (by @MarvinSchenkel in #6756)
- Fix Sendspin players not marking items played when playback starts near the end (by @maximmaxim345 in #6770)
- Restrict what the image loader hands to ffmpeg (by @MarvinSchenkel in #6771)
- Require the Supervisor as peer for Home Assistant Ingress requests (by @MarvinSchenkel in #6772)
- Show Apple Music names in the user's language (by @MarvinSchenkel in #6775)
- Stop a Sonos from playing music again after the queue has finished (by @marcelveldt in #6782)
- Fix album covers not loading when archive.org is slow or down (by @OzGav in #6787)

##### Other Changes

- Only allow releases to be started from the dev branch (stable) (by @marcelveldt in #6674)

##### 🧰 Maintenance and dependency bumps

- Fix release notes listing changes that did not ship in a stable patch release (by @marcelveldt in #6672)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@Kiranwin, @MarvinSchenkel, @NasaGeek, @OzGav, @bcl79, @fmunkes, @jdaberkow, @marcelveldt, @maximmaxim345

## 2.10.5-upnext.4

Built from [Music Assistant 2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server, with an A-Z strip

### Upstream release notes for 2.10.5

#### 📦 Stable Release

_Changes since [2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4)_

##### 🐛 Bugfixes

- Fix OpenSubsonic credential preservation during reconfiguration (by @teancom in #6376)
- Stop the audio analysis background scan from spawning a task per track (by @balloobbot in #6384)
- Update py-opensonic to 10.4.1 (by @khers in #6388)
- Fix announcements on a speaker group playing out of sync (by @marcelveldt in #6392)
- Remove stale author/narrator links when an audiobook is overwritten (by @fmunkes in #6397)
- Fix shuffle/repeat failing on players playing a dynamic mix (by @marcelveldt in #6404)
- Move the ibroadcast item mapping to strings only (by @robsonke in #6405)
- Fix false permission error opening an artist page (by @marcelveldt in #6411)
- Updates token management to allow PlexHome users to import their own libraries (by @romain38 in #6426)
- Keep the stale mapping pass from emptying a library on mismatched ids (by @RyanAtTanagra in #6427)
- Fix resume position after fallback announcements (by @sickkick in #6429)
- Fix Snapcast volume/mute routing to idle native player when Sendspin is active (by @tortfeaser in #6432)
- Fix YTMusic album resolution crash on null audioPlaylistId (by @frosty-geek in #6435)
- Fix external auth consent banner being hidden by ad-blocker filters (by @lanquarden in #6443)
- Keep one failing provider from aborting album, artist and genre playback (by @teancom in #6446)
- Attribute synced progress to the reporting provider instance (by @fmunkes in #6450)
- Stop a group's queue when it is powered off outside Music Assistant (by @marcelveldt in #6452)
- Skip CUE sheets with a missing audio file when browsing (by @OzGav in #6463)
- Reconnect radio streams that go silent before playback gives up (by @OzGav in #6466)
- Allow a speaker to rejoin a group right after the group broke up (by @marcelveldt in #6473)
- Fix a speaker group going silent when one room is powered off while another joins (by @marcelveldt in #6474)
- Link ARD Audiothek episodes to their own podcast (by @OzGav in #6488)
- Fix Spotify dropping out on Sonos after resuming near the end of a track (by @marcelveldt in #6497)
- Keep manually linked genres when a music provider syncs (by @MarvinSchenkel in #6499)
- Only defer the next-track preload for realtime single-stream sources (by @marcelveldt in #6500)
- Fix an idle sync group dissolving in the middle of a member change (by @marcelveldt in #6501)
- Stop Apple Music from adding empty albums whose songs were withdrawn from the catalog (by @MarvinSchenkel in #6502)
- Resume audiobooks and podcast episodes at their saved position when the queue moves on (by @MarvinSchenkel in #6503)
- Acquire the narrators from book metadata in Audiobookshelf (by @fmunkes in #6504)
- Fix an announcement or play command on a grouped speaker locking up during a group change (by @marcelveldt in #6505)
- Fix a play command on a synced speaker locking up during a group change (by @marcelveldt in #6510)
- Fix Nicovideo feed artists not matching library items (by @marcelveldt in #6511)
- Fix Plex login for users the server is shared with (by @aevans0001 in #6513)
- Keep the library's housekeeping state when the music settings are saved (by @marcelveldt in #6514)
- Stop Cast flow playback from skipping an extra track after pressing next (by @MarvinSchenkel in #6518)
- Keep task schedules and run history when saving the Tasks settings (by @marcelveldt in #6522)
- Keep a group playing when the speaker leading it is powered off (by @marcelveldt in #6525)
- Fix static on Squeezelite sync groups when playing live sources like the AirPlay Receiver (by @MarvinSchenkel in #6529)
- Fix external playback not tracked after a player leaves a Sendspin group (by @MarvinSchenkel in #6530)
- Keep the WiiM queue on the right track when an event is missed (by @MarvinSchenkel in #6532)
- Keep filling a seed pool past one unproductive radio batch (by @balloob in #6535)
- Don't flag cleanly finished HTTP audio streams as failed (by @MarvinSchenkel in #6536)
- Fix filesystem sync not removing deleted files with an uppercase extension (by @OzGav in #6539)
- Fix scrobblers submitting a track twice (by @MarvinSchenkel in #6556)
- Keep DLNA players available when firmware sends a wrong Content-Length (by @MarvinSchenkel in #6557)
- Fix YouTube Music album versions failing on a zero-height thumbnail (by @MarvinSchenkel in #6561)
- Fix crossfades turning into hard cuts on players that buffer far ahead (by @marcelveldt in #6569)
- Honor HTTP proxy environment variables (by @MarvinSchenkel in #6572)
- Fix a stopped queue keeping a stream open at the music source (by @marcelveldt in #6573)
- Keep a track playable when its music source has no free stream (by @marcelveldt in #6576)
- Fix a paused player keeping its music source busy for minutes (by @marcelveldt in #6577)
- Fix Spotify app pairing not finding the device on hosts with Docker networks (by @MarvinSchenkel in #6578)
- Show Spotify top tracks when a custom client ID is set (by @marcelveldt in #6583)
- Fix Bandcamp requests returning an HTML challenge page instead of JSON (by @MarvinSchenkel in #6592)
- Deezer: fix resume from other devices and a missing timeout (by @jdaberkow in #6596)
- Resolve the current TuneIn stream url at playback time (by @MarvinSchenkel in #6606)
- Stop playback jumping back to the first track when a player reconnects (by @marcelveldt in #6608)
- Fix a universal player getting a new id on every restart (by @MarvinSchenkel in #6610)
- Show Spotify new releases and genres when a custom client ID is set (by @marcelveldt in #6615)
- Keep YouTube Music searches out of your YouTube search history (by @MarvinSchenkel in #6643)

##### Other Changes

- Fix Sonos speakers getting stuck on the wrong playback state (by @marcelveldt in #6395)

##### 🧰 Maintenance and dependency bumps

- Update various code owners (by @OzGav in #6485)
- Update aioslimproto to 3.2.3 (by @MarvinSchenkel in #6570)
- Update airplay-cli to v0.5.5 (by @musicassistant-bot[bot] in #6637)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @RyanAtTanagra, @aevans0001, @balloob, @balloobbot, @fmunkes, @frosty-geek, @jdaberkow, @khers, @lanquarden, @marcelveldt, @robsonke, @romain38, @sickkick, @teancom, @tortfeaser

## 2.10.5-upnext.3

Built from [Music Assistant 2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Add a paged playlist contents command
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings
- **frontend** — Page a playlist's tracks from the server

### Upstream release notes for 2.10.5

#### 📦 Stable Release

_Changes since [2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4)_

##### 🐛 Bugfixes

- Fix OpenSubsonic credential preservation during reconfiguration (by @teancom in #6376)
- Stop the audio analysis background scan from spawning a task per track (by @balloobbot in #6384)
- Update py-opensonic to 10.4.1 (by @khers in #6388)
- Fix announcements on a speaker group playing out of sync (by @marcelveldt in #6392)
- Remove stale author/narrator links when an audiobook is overwritten (by @fmunkes in #6397)
- Fix shuffle/repeat failing on players playing a dynamic mix (by @marcelveldt in #6404)
- Move the ibroadcast item mapping to strings only (by @robsonke in #6405)
- Fix false permission error opening an artist page (by @marcelveldt in #6411)
- Updates token management to allow PlexHome users to import their own libraries (by @romain38 in #6426)
- Keep the stale mapping pass from emptying a library on mismatched ids (by @RyanAtTanagra in #6427)
- Fix resume position after fallback announcements (by @sickkick in #6429)
- Fix Snapcast volume/mute routing to idle native player when Sendspin is active (by @tortfeaser in #6432)
- Fix YTMusic album resolution crash on null audioPlaylistId (by @frosty-geek in #6435)
- Fix external auth consent banner being hidden by ad-blocker filters (by @lanquarden in #6443)
- Keep one failing provider from aborting album, artist and genre playback (by @teancom in #6446)
- Attribute synced progress to the reporting provider instance (by @fmunkes in #6450)
- Stop a group's queue when it is powered off outside Music Assistant (by @marcelveldt in #6452)
- Skip CUE sheets with a missing audio file when browsing (by @OzGav in #6463)
- Reconnect radio streams that go silent before playback gives up (by @OzGav in #6466)
- Allow a speaker to rejoin a group right after the group broke up (by @marcelveldt in #6473)
- Fix a speaker group going silent when one room is powered off while another joins (by @marcelveldt in #6474)
- Link ARD Audiothek episodes to their own podcast (by @OzGav in #6488)
- Fix Spotify dropping out on Sonos after resuming near the end of a track (by @marcelveldt in #6497)
- Keep manually linked genres when a music provider syncs (by @MarvinSchenkel in #6499)
- Only defer the next-track preload for realtime single-stream sources (by @marcelveldt in #6500)
- Fix an idle sync group dissolving in the middle of a member change (by @marcelveldt in #6501)
- Stop Apple Music from adding empty albums whose songs were withdrawn from the catalog (by @MarvinSchenkel in #6502)
- Resume audiobooks and podcast episodes at their saved position when the queue moves on (by @MarvinSchenkel in #6503)
- Acquire the narrators from book metadata in Audiobookshelf (by @fmunkes in #6504)
- Fix an announcement or play command on a grouped speaker locking up during a group change (by @marcelveldt in #6505)
- Fix a play command on a synced speaker locking up during a group change (by @marcelveldt in #6510)
- Fix Nicovideo feed artists not matching library items (by @marcelveldt in #6511)
- Fix Plex login for users the server is shared with (by @aevans0001 in #6513)
- Keep the library's housekeeping state when the music settings are saved (by @marcelveldt in #6514)
- Stop Cast flow playback from skipping an extra track after pressing next (by @MarvinSchenkel in #6518)
- Keep task schedules and run history when saving the Tasks settings (by @marcelveldt in #6522)
- Keep a group playing when the speaker leading it is powered off (by @marcelveldt in #6525)
- Fix static on Squeezelite sync groups when playing live sources like the AirPlay Receiver (by @MarvinSchenkel in #6529)
- Fix external playback not tracked after a player leaves a Sendspin group (by @MarvinSchenkel in #6530)
- Keep the WiiM queue on the right track when an event is missed (by @MarvinSchenkel in #6532)
- Keep filling a seed pool past one unproductive radio batch (by @balloob in #6535)
- Don't flag cleanly finished HTTP audio streams as failed (by @MarvinSchenkel in #6536)
- Fix filesystem sync not removing deleted files with an uppercase extension (by @OzGav in #6539)
- Fix scrobblers submitting a track twice (by @MarvinSchenkel in #6556)
- Keep DLNA players available when firmware sends a wrong Content-Length (by @MarvinSchenkel in #6557)
- Fix YouTube Music album versions failing on a zero-height thumbnail (by @MarvinSchenkel in #6561)
- Fix crossfades turning into hard cuts on players that buffer far ahead (by @marcelveldt in #6569)
- Honor HTTP proxy environment variables (by @MarvinSchenkel in #6572)
- Fix a stopped queue keeping a stream open at the music source (by @marcelveldt in #6573)
- Keep a track playable when its music source has no free stream (by @marcelveldt in #6576)
- Fix a paused player keeping its music source busy for minutes (by @marcelveldt in #6577)
- Fix Spotify app pairing not finding the device on hosts with Docker networks (by @MarvinSchenkel in #6578)
- Show Spotify top tracks when a custom client ID is set (by @marcelveldt in #6583)
- Fix Bandcamp requests returning an HTML challenge page instead of JSON (by @MarvinSchenkel in #6592)
- Deezer: fix resume from other devices and a missing timeout (by @jdaberkow in #6596)
- Resolve the current TuneIn stream url at playback time (by @MarvinSchenkel in #6606)
- Stop playback jumping back to the first track when a player reconnects (by @marcelveldt in #6608)
- Fix a universal player getting a new id on every restart (by @MarvinSchenkel in #6610)
- Show Spotify new releases and genres when a custom client ID is set (by @marcelveldt in #6615)
- Keep YouTube Music searches out of your YouTube search history (by @MarvinSchenkel in #6643)

##### Other Changes

- Fix Sonos speakers getting stuck on the wrong playback state (by @marcelveldt in #6395)

##### 🧰 Maintenance and dependency bumps

- Update various code owners (by @OzGav in #6485)
- Update aioslimproto to 3.2.3 (by @MarvinSchenkel in #6570)
- Update airplay-cli to v0.5.5 (by @musicassistant-bot[bot] in #6637)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @RyanAtTanagra, @aevans0001, @balloob, @balloobbot, @fmunkes, @frosty-geek, @jdaberkow, @khers, @lanquarden, @marcelveldt, @robsonke, @romain38, @sickkick, @teancom, @tortfeaser

## 2.10.5-upnext.2

Built from [Music Assistant 2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Let a layout file drop duplicate recommendation rows, hide
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Test MPD high-resolution multichannel settings
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.5

#### 📦 Stable Release

_Changes since [2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4)_

##### 🐛 Bugfixes

- Fix OpenSubsonic credential preservation during reconfiguration (by @teancom in #6376)
- Stop the audio analysis background scan from spawning a task per track (by @balloobbot in #6384)
- Update py-opensonic to 10.4.1 (by @khers in #6388)
- Fix announcements on a speaker group playing out of sync (by @marcelveldt in #6392)
- Remove stale author/narrator links when an audiobook is overwritten (by @fmunkes in #6397)
- Fix shuffle/repeat failing on players playing a dynamic mix (by @marcelveldt in #6404)
- Move the ibroadcast item mapping to strings only (by @robsonke in #6405)
- Fix false permission error opening an artist page (by @marcelveldt in #6411)
- Updates token management to allow PlexHome users to import their own libraries (by @romain38 in #6426)
- Keep the stale mapping pass from emptying a library on mismatched ids (by @RyanAtTanagra in #6427)
- Fix resume position after fallback announcements (by @sickkick in #6429)
- Fix Snapcast volume/mute routing to idle native player when Sendspin is active (by @tortfeaser in #6432)
- Fix YTMusic album resolution crash on null audioPlaylistId (by @frosty-geek in #6435)
- Fix external auth consent banner being hidden by ad-blocker filters (by @lanquarden in #6443)
- Keep one failing provider from aborting album, artist and genre playback (by @teancom in #6446)
- Attribute synced progress to the reporting provider instance (by @fmunkes in #6450)
- Stop a group's queue when it is powered off outside Music Assistant (by @marcelveldt in #6452)
- Skip CUE sheets with a missing audio file when browsing (by @OzGav in #6463)
- Reconnect radio streams that go silent before playback gives up (by @OzGav in #6466)
- Allow a speaker to rejoin a group right after the group broke up (by @marcelveldt in #6473)
- Fix a speaker group going silent when one room is powered off while another joins (by @marcelveldt in #6474)
- Link ARD Audiothek episodes to their own podcast (by @OzGav in #6488)
- Fix Spotify dropping out on Sonos after resuming near the end of a track (by @marcelveldt in #6497)
- Keep manually linked genres when a music provider syncs (by @MarvinSchenkel in #6499)
- Only defer the next-track preload for realtime single-stream sources (by @marcelveldt in #6500)
- Fix an idle sync group dissolving in the middle of a member change (by @marcelveldt in #6501)
- Stop Apple Music from adding empty albums whose songs were withdrawn from the catalog (by @MarvinSchenkel in #6502)
- Resume audiobooks and podcast episodes at their saved position when the queue moves on (by @MarvinSchenkel in #6503)
- Acquire the narrators from book metadata in Audiobookshelf (by @fmunkes in #6504)
- Fix an announcement or play command on a grouped speaker locking up during a group change (by @marcelveldt in #6505)
- Fix a play command on a synced speaker locking up during a group change (by @marcelveldt in #6510)
- Fix Nicovideo feed artists not matching library items (by @marcelveldt in #6511)
- Fix Plex login for users the server is shared with (by @aevans0001 in #6513)
- Keep the library's housekeeping state when the music settings are saved (by @marcelveldt in #6514)
- Stop Cast flow playback from skipping an extra track after pressing next (by @MarvinSchenkel in #6518)
- Keep task schedules and run history when saving the Tasks settings (by @marcelveldt in #6522)
- Keep a group playing when the speaker leading it is powered off (by @marcelveldt in #6525)
- Fix static on Squeezelite sync groups when playing live sources like the AirPlay Receiver (by @MarvinSchenkel in #6529)
- Fix external playback not tracked after a player leaves a Sendspin group (by @MarvinSchenkel in #6530)
- Keep the WiiM queue on the right track when an event is missed (by @MarvinSchenkel in #6532)
- Keep filling a seed pool past one unproductive radio batch (by @balloob in #6535)
- Don't flag cleanly finished HTTP audio streams as failed (by @MarvinSchenkel in #6536)
- Fix filesystem sync not removing deleted files with an uppercase extension (by @OzGav in #6539)
- Fix scrobblers submitting a track twice (by @MarvinSchenkel in #6556)
- Keep DLNA players available when firmware sends a wrong Content-Length (by @MarvinSchenkel in #6557)
- Fix YouTube Music album versions failing on a zero-height thumbnail (by @MarvinSchenkel in #6561)
- Fix crossfades turning into hard cuts on players that buffer far ahead (by @marcelveldt in #6569)
- Honor HTTP proxy environment variables (by @MarvinSchenkel in #6572)
- Fix a stopped queue keeping a stream open at the music source (by @marcelveldt in #6573)
- Keep a track playable when its music source has no free stream (by @marcelveldt in #6576)
- Fix a paused player keeping its music source busy for minutes (by @marcelveldt in #6577)
- Fix Spotify app pairing not finding the device on hosts with Docker networks (by @MarvinSchenkel in #6578)
- Show Spotify top tracks when a custom client ID is set (by @marcelveldt in #6583)
- Fix Bandcamp requests returning an HTML challenge page instead of JSON (by @MarvinSchenkel in #6592)
- Deezer: fix resume from other devices and a missing timeout (by @jdaberkow in #6596)
- Resolve the current TuneIn stream url at playback time (by @MarvinSchenkel in #6606)
- Stop playback jumping back to the first track when a player reconnects (by @marcelveldt in #6608)
- Fix a universal player getting a new id on every restart (by @MarvinSchenkel in #6610)
- Show Spotify new releases and genres when a custom client ID is set (by @marcelveldt in #6615)
- Keep YouTube Music searches out of your YouTube search history (by @MarvinSchenkel in #6643)

##### Other Changes

- Fix Sonos speakers getting stuck on the wrong playback state (by @marcelveldt in #6395)

##### 🧰 Maintenance and dependency bumps

- Update various code owners (by @OzGav in #6485)
- Update aioslimproto to 3.2.3 (by @MarvinSchenkel in #6570)
- Update airplay-cli to v0.5.5 (by @musicassistant-bot[bot] in #6637)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @RyanAtTanagra, @aevans0001, @balloob, @balloobbot, @fmunkes, @frosty-geek, @jdaberkow, @khers, @lanquarden, @marcelveldt, @robsonke, @romain38, @sickkick, @teancom, @tortfeaser

## 2.10.5-upnext.1

Built from [Music Assistant 2.10.5](https://github.com/music-assistant/server/releases/tag/2.10.5), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.5

#### 📦 Stable Release

_Changes since [2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4)_

##### 🚀 Features and enhancements

- Link existing libraries to MusicBrainz in the background (by @marcelveldt in #6496)

##### 🐛 Bugfixes

- Fix OpenSubsonic credential preservation during reconfiguration (by @teancom in #6376)
- Stop the audio analysis background scan from spawning a task per track (by @balloobbot in #6384)
- Update py-opensonic to 10.4.1 (by @khers in #6388)
- Fix announcements on a speaker group playing out of sync (by @marcelveldt in #6392)
- Remove stale author/narrator links when an audiobook is overwritten (by @fmunkes in #6397)
- Fix shuffle/repeat failing on players playing a dynamic mix (by @marcelveldt in #6404)
- Move the ibroadcast item mapping to strings only (by @robsonke in #6405)
- Fix false permission error opening an artist page (by @marcelveldt in #6411)
- Updates token management to allow PlexHome users to import their own libraries (by @romain38 in #6426)
- Keep the stale mapping pass from emptying a library on mismatched ids (by @RyanAtTanagra in #6427)
- Fix resume position after fallback announcements (by @sickkick in #6429)
- Fix Snapcast volume/mute routing to idle native player when Sendspin is active (by @tortfeaser in #6432)
- Fix YTMusic album resolution crash on null audioPlaylistId (by @frosty-geek in #6435)
- Fix external auth consent banner being hidden by ad-blocker filters (by @lanquarden in #6443)
- Keep one failing provider from aborting album, artist and genre playback (by @teancom in #6446)
- Attribute synced progress to the reporting provider instance (by @fmunkes in #6450)
- Stop a group's queue when it is powered off outside Music Assistant (by @marcelveldt in #6452)
- Skip CUE sheets with a missing audio file when browsing (by @OzGav in #6463)
- Reconnect radio streams that go silent before playback gives up (by @OzGav in #6466)
- Allow a speaker to rejoin a group right after the group broke up (by @marcelveldt in #6473)
- Fix a speaker group going silent when one room is powered off while another joins (by @marcelveldt in #6474)
- Link ARD Audiothek episodes to their own podcast (by @OzGav in #6488)
- Fix Spotify dropping out on Sonos after resuming near the end of a track (by @marcelveldt in #6497)
- Keep manually linked genres when a music provider syncs (by @MarvinSchenkel in #6499)
- Only defer the next-track preload for realtime single-stream sources (by @marcelveldt in #6500)
- Fix an idle sync group dissolving in the middle of a member change (by @marcelveldt in #6501)
- Stop Apple Music from adding empty albums whose songs were withdrawn from the catalog (by @MarvinSchenkel in #6502)
- Resume audiobooks and podcast episodes at their saved position when the queue moves on (by @MarvinSchenkel in #6503)
- Acquire the narrators from book metadata in Audiobookshelf (by @fmunkes in #6504)
- Fix an announcement or play command on a grouped speaker locking up during a group change (by @marcelveldt in #6505)
- Fix a play command on a synced speaker locking up during a group change (by @marcelveldt in #6510)
- Fix Nicovideo feed artists not matching library items (by @marcelveldt in #6511)
- Fix Plex login for users the server is shared with (by @aevans0001 in #6513)
- Keep the library's housekeeping state when the music settings are saved (by @marcelveldt in #6514)
- Stop Cast flow playback from skipping an extra track after pressing next (by @MarvinSchenkel in #6518)
- Keep task schedules and run history when saving the Tasks settings (by @marcelveldt in #6522)
- Keep a group playing when the speaker leading it is powered off (by @marcelveldt in #6525)
- Fix static on Squeezelite sync groups when playing live sources like the AirPlay Receiver (by @MarvinSchenkel in #6529)
- Fix external playback not tracked after a player leaves a Sendspin group (by @MarvinSchenkel in #6530)
- Keep the WiiM queue on the right track when an event is missed (by @MarvinSchenkel in #6532)
- Keep filling a seed pool past one unproductive radio batch (by @balloob in #6535)
- Don't flag cleanly finished HTTP audio streams as failed (by @MarvinSchenkel in #6536)
- Fix filesystem sync not removing deleted files with an uppercase extension (by @OzGav in #6539)
- Fix scrobblers submitting a track twice (by @MarvinSchenkel in #6556)
- Keep DLNA players available when firmware sends a wrong Content-Length (by @MarvinSchenkel in #6557)
- Fix YouTube Music album versions failing on a zero-height thumbnail (by @MarvinSchenkel in #6561)
- Fix crossfades turning into hard cuts on players that buffer far ahead (by @marcelveldt in #6569)
- Honor HTTP proxy environment variables (by @MarvinSchenkel in #6572)
- Fix a stopped queue keeping a stream open at the music source (by @marcelveldt in #6573)
- Keep a track playable when its music source has no free stream (by @marcelveldt in #6576)
- Fix a paused player keeping its music source busy for minutes (by @marcelveldt in #6577)
- Fix Spotify app pairing not finding the device on hosts with Docker networks (by @MarvinSchenkel in #6578)
- Show Spotify top tracks when a custom client ID is set (by @marcelveldt in #6583)
- Fix Bandcamp requests returning an HTML challenge page instead of JSON (by @MarvinSchenkel in #6592)
- Deezer: fix resume from other devices and a missing timeout (by @jdaberkow in #6596)
- Resolve the current TuneIn stream url at playback time (by @MarvinSchenkel in #6606)
- Stop playback jumping back to the first track when a player reconnects (by @marcelveldt in #6608)
- Fix a universal player getting a new id on every restart (by @MarvinSchenkel in #6610)
- Show Spotify new releases and genres when a custom client ID is set (by @marcelveldt in #6615)
- Keep YouTube Music searches out of your YouTube search history (by @MarvinSchenkel in #6643)

##### 🎨 Frontend Changes

- Use Escape for back navigation (by @teancom in [#2850](https://github.com/music-assistant/frontend/pull/2850))
- Press Space to play or pause (by @pierosavi in [#2714](https://github.com/music-assistant/frontend/pull/2714))
- Keep TanStack Form packages on the same version (by @marcelveldt in [#2858](https://github.com/music-assistant/frontend/pull/2858))
- Bump vue-i18n from 11.4.10 to 11.4.12 (by @[dependabot[bot]](https://github.com/apps/dependabot) in [#2819](https://github.com/music-assistant/frontend/pull/2819))
- Bump typescript-eslint from 8.68.0 to 8.70.1 (by @[dependabot[bot]](https://github.com/apps/dependabot) in [#2816](https://github.com/music-assistant/frontend/pull/2816))
- Pick where your music lives: folder picker and Storage settings (by @marcelveldt in [#2860](https://github.com/music-assistant/frontend/pull/2860))
- Open the start page after logging out (by @marcelveldt in [#2873](https://github.com/music-assistant/frontend/pull/2873))

##### Other Changes

- Fix Sonos speakers getting stuck on the wrong playback state (by @marcelveldt in #6395)

##### 🧰 Maintenance and dependency bumps

<details>
<summary>8 changes</summary>

- Request Copilot review only after CI passes (by @chrisuthe in #6462)
- Update various code owners (by @OzGav in #6485)
- Keep runtime state of core modules when saving their settings (by @marcelveldt in #6519)
- Tell Copilot the frontend ships in lockstep with the server (by @marcelveldt in #6523)
- Update aioslimproto to 3.2.3 (by @MarvinSchenkel in #6570)
- Fix missing Local files tracks in folders named like the source folder (by @marcelveldt in #6581)
- Bind the Sendspin server to a free port in full-server test fixtures (by @teancom in #6590)
- Update airplay-cli to v0.5.5 (by @musicassistant-bot[bot] in #6637)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @RyanAtTanagra, @aevans0001, @balloob, @balloobbot, @chrisuthe, @fmunkes, @frosty-geek, @jdaberkow, @khers, @lanquarden, @marcelveldt, @pierosavi, @robsonke, @romain38, @sickkick, @teancom, @tortfeaser

## 2.10.4-upnext.20

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.19

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.18

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Add HVSC SID rendering provider with stereo widening
- **server** — Build the upstream sidplayfp CLI with SIDLite for the runtime image
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.17

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Add High Voltage SID Collection (HVSC) music provider
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.16

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Add High Voltage SID Collection (HVSC) music provider
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.15

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **server** — Add High Voltage SID Collection (HVSC) music provider
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.14

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.13

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.12

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **server** — Preserve multichannel PCM and convert DSD safely
- **server** — Recognize DFF streams as DSD for PCM buffer accounting
- **server** — Preserve direct DSD stereo downmix gain
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.11

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.10

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.9

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.8

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.7

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Add an A-Z strip to selected library listings

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.6

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Put an A-Z strip above every library listing

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.5

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Put an A-Z strip above every library listing

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.4

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Put an A-Z strip above every library listing

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.3

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing start at a first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Put an A-Z strip above every library listing

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.2

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Let a library listing be narrowed to one first letter
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
- **frontend** — Offer a jump to a first letter in every library listing

### Upstream release notes for 2.10.4

#### 📦 Stable Release

_Changes since [2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3)_

##### 🚀 Features and enhancements

- Let the sample rates setting apply to Sonos players (by @RyanAtTanagra in #6356)

##### 🐛 Bugfixes

- Keep provider item lookups scoped to their own media type (by @jdaberkow in #6203)
- Keep the duplicate track walk from freezing the library database (by @OzGav in #6236)
- Stop a hostname in the Published IP address setting from breaking playback (by @marcelveldt in #6305)
- Fill in unplayable album tracks from another provider (by @OzGav in #6310)
- Fix Squeezelite players sometimes playing static instead of music (by @marcelveldt in #6311)
- Fix Squeezelite players going silent when switching tracks quickly (by @marcelveldt in #6316)
- Keep retrying YouTube Music when the PO Token server is not up yet (by @CodeCommander in #6326)
- Log an unavailable player at debug level while polling (by @balloob in #6336)
- Let users control their own connected client player (by @MarvinSchenkel in #6340)
- Show Qobuz tracks played outside the library in Recently played (by @chrisuthe in #6347)
- Drop provider mappings for items the provider no longer has (by @RyanAtTanagra in #6355)
- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6362)
- Ensure that the in-library view doesn't "lose" media items during a socket update in Audiobookshelf (by @fmunkes in #6363)
- Return HTTP 400 instead of 500 for a non-JSON login request body (by @MarvinSchenkel in #6371)
- Treat YouTube Music as a realtime source (by @MarvinSchenkel in #6373)

##### Other Changes

- Fix library artists and albums picking up an invalid provider link (by @marcelveldt in #6366)

##### 🧰 Maintenance and dependency bumps

- Fix memory build-up when a crossfade gets interrupted (by @marcelveldt in #6341)
- Clarify that manual button presses are needed for Spotify setup flow (by @remon1496 in #6383)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@CodeCommander, @MarvinSchenkel, @OzGav, @RyanAtTanagra, @balloob, @chrisuthe, @fmunkes, @jdaberkow, @marcelveldt, @remon1496

## 2.10.4-upnext.1

Built from [Music Assistant 2.10.4](https://github.com/music-assistant/server/releases/tag/2.10.4), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go

## 2.10.3-upnext.1

Built from [Music Assistant 2.10.3](https://github.com/music-assistant/server/releases/tag/2.10.3), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go

### Upstream release notes for 2.10.3

#### 📦 Stable Release

_Changes since [2.10.2](https://github.com/music-assistant/server/releases/tag/2.10.2)_

##### 🚀 Features and enhancements

- Align party and music quiz plugin icons with the frontend menu (by @MarvinSchenkel in #6258)
- Default the global autoplay setting to off (by @MarvinSchenkel in #6276)

##### 🐛 Bugfixes

- Play the newest episode when you ask for the latest one (by @OzGav in #6178)
- Show ARD Audiothek episodes in the right order (by @OzGav in #6179)
- Deezer: keep cover art and artist on user-uploaded tracks (by @jdaberkow in #6202)
- Play a plain URL instead of a random track for users with a provider filter (by @MarvinSchenkel in #6205)
- Fix sidebar shortcuts stuck after a provider was removed (by @OzGav in #6207)
- Fix Deezer account isolation and clarify authentication failures (by @jdaberkow in #6213)
- Fix Plex Connect starting the wrong track in large queues (by @MarvinSchenkel in #6217)
- Fix Sonic Similarity not loading when the database holds a corrupt analysis row (by @MarvinSchenkel in #6218)
- Sort Apple Music library by the date you actually added items (by @MarvinSchenkel in #6219)
- Fix players not regrouping after an announcement on a synced player (by @MarvinSchenkel in #6220)
- Route generic LinkPlay OEM devices to the generic WiiM backend (by @OzGav in #6223)
- Plex provider - incorrectly accepts empty media container as lyrics (by @caraar12345 in #6229)
- Keep local playlist covers in subfolders instead of replacing them with a collage (by @OzGav in #6230)
- Stop TuneIn sync treating non-favourite stations as failed items (by @OzGav in #6231)
- Keep Sonos S1 playback events from blocking the event loop (by @OzGav in #6235)
- Skip corrupt audio files instead of crashing the play request (by @OzGav in #6242)
- Tidal: fix playback of tracks that have a Dolby Atmos version (by @jozefKruszynski in #6244)
- Fix Jellyfin 12 playback and artwork (by @MarvinSchenkel in #6251)
- Fix a single-track Endless Mix looping over the same few songs (by @MarvinSchenkel in #6254)
- Show the station logo instead of the previous track's artwork when a radio starts (by @OzGav in #6256)
- Fix preset slot assignment and xml encoding in Bose Soundtouch (by @fmunkes in #6260)
- Fix the Profiler plugin leaking memory during CPU profiling (by @marcelveldt in #6266)
- Keep the MilkDrop visualizer alive on tracks longer than the audio buffer (by @jozefKruszynski in #6272)
- Stop Sonos speakers cutting out a couple of tracks in (by @marcelveldt in #6278)

##### 🧰 Maintenance and dependency bumps

<details>
<summary>7 changes</summary>

- Rename the DI provider to Digitally Imported (by @OzGav in #6197)
- Use the coloured Sendspin logo for the provider icon (by @MarvinSchenkel in #6225)
- Pace a stream by what is being served (by @marcelveldt in #6237)
- BBC Sounds: remove duplicated function (by @kieranhogg in #6245)
- Say so when a Sonos speaker cannot play a track (by @marcelveldt in #6246)
- Keep Sonos playing an album of short tracks (by @marcelveldt in #6247)
- Enabling debug logging no longer slows the server down (by @marcelveldt in #6265)

</details>

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @caraar12345, @fmunkes, @jdaberkow, @jozefKruszynski, @kieranhogg, @marcelveldt

## 2.10.2-upnext.1

Built from [Music Assistant 2.10.2](https://github.com/music-assistant/server/releases/tag/2.10.2), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go

### Upstream release notes for 2.10.2

#### 📦 Stable Release

_Changes since [2.10.1](https://github.com/music-assistant/server/releases/tag/2.10.1)_

##### 🚀 Features and enhancements

- Align smart playlists similar music with Endless Mixes (by @MarvinSchenkel in #6121)
- Set a global default for the Autoplay and Crossfade switches (by @MarvinSchenkel in #6130)
- Clarify the global Autoplay and crossfade default toggles (by @MarvinSchenkel in #6187)

##### 🐛 Bugfixes

- Fix filesystem scan crash on non-decimal digits in names (by @OzGav in #6102)
- Attach the parent album to imported album tracks (by @OzGav in #6111)
- Default the Fully Kiosk output codec to AAC (by @OzGav in #6112)
- Spotify: skip empty entries when syncing library albums (by @MarvinSchenkel in #6114)
- Fix missing tracks on albums for collaboration tracks in YouTube Music (by @MarvinSchenkel in #6115)
- Sonos speakers now play tracks you add to the queue (by @marcelveldt in #6116)
- Fix BBC Sounds recommendations not loading (by @MarvinSchenkel in #6117)
- Restore pairing token support in Sendspin setup flow (by @meiser79 in #6122)
- Apple Music: don't report purchase-only library items as available (by @anthonws in #6123)
- Clean up sidebar shortcuts when a music provider is removed (by @OzGav in #6124)
- Crossfades no longer shrink to a few seconds on slower sources (by @marcelveldt in #6128)
- Newly created tokens now show up in the token list (by @marcelveldt in #6131)
- Fix various issues with enqueuing the next track (by @marcelveldt in #6132)
- Fix raw PCM input being decoded with the source codec (by @OzGav in #6137)
- Fix crossfade on enqueue-capable speakers (like Sonos) when audio source is Spotify through Soloist (by @marcelveldt in #6141)
- AI DJ no longer goes quiet after the queue is cleared (by @MarvinSchenkel in #6142)
- Crossfade setting changes now apply at the next track on flow mode players (by @MarvinSchenkel in #6143)
- Keep core/tasks parsable when the scheduler persists its state (by @OzGav in #6145)
- Show why a Podcast Index login or episode lookup failed (by @OzGav in #6146)
- Fix BBC Sounds sometimes using library ID instead of provider ID for listenting status update (by @kieranhogg in #6150)
- Use artist top tracks when sampling genre and dynamic radio seeds (by @jozefKruszynski in #6155)
- Fix Internet Archive search missing Live Music Archive content (by @OzGav in #6157)
- Seeking within a track on Sonos now takes effect right away (by @marcelveldt in #6158)
- Allow up to 3 concurrent YouTube Music streams (by @MarvinSchenkel in #6160)
- Show library tracks in the Recently played playlist (by @MarvinSchenkel in #6161)
- Fix leaked aiohttp session when an AirPlay control connection drops (by @MarvinSchenkel in #6162)
- Fix broken nl-NL Alexa invocation phrase (by @R3inoudR in #6164)
- Deezer: fix multiple instances sharing the same account (by @jdaberkow in #6169)
- Skip a Spotify track Spotify refuses, instead of logging a crash (by @marcelveldt in #6171)
- Cheaper track changes: Spotify Soloist advertises its real single-stream limit (by @marcelveldt in #6172)
- Deezer: fix seeking landing short of the requested position (by @jdaberkow in #6174)
- Fix spotify soloist new download (by @aauren in #6176)
- AirPlay: fall back to the default port when discovery has no port (by @MarvinSchenkel in #6185)
- Make Music Trivia title questions answerable (by @MarvinSchenkel in #6189)
- Set Home for PulseAudio (by @aauren in #6190)

##### 🧰 Maintenance and dependency bumps

- Treat the iBroadcast library the same as others that contain a user's tracks (by @OzGav in #6147)
- Quieter track changes: don't warn when the next track has to wait for a free Spotify slot (by @marcelveldt in #6170)

#### :bow: Thanks to our contributors

Special thanks to the following contributors who helped with this release:

@MarvinSchenkel, @OzGav, @R3inoudR, @aauren, @anthonws, @chrisuthe, @jdaberkow, @jozefKruszynski, @kieranhogg, @marcelveldt, @meiser79

## 2.10.1-upnext.1

Built from [Music Assistant 2.10.1](https://github.com/music-assistant/server/releases/tag/2.10.1), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go

## 2.10.0-upnext.4

Built from [Music Assistant 2.10.0](https://github.com/music-assistant/server/releases/tag/2.10.0), with these patches applied:

- **server** — Surface the Pocket Casts Up Next queue as a podcast
- **server** — Stop re-asking Pocket Casts for the same account-wide status
- **server** — Give the browse folders their episodes' show notes
- **server** — Install the patched frontend wheel over the pinned one
- **server** — Look for a user-supplied app_vars.json in the add-on data directory
- **frontend** — Refuse to render form controls from metadata markdown
- **frontend** — Show a podcast episode's show notes where lyrics go
