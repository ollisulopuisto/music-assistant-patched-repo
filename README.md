# Patched Music Assistant add-ons

A Home Assistant add-on repository. It serves two add-ons:

- **Music Assistant+** — Music Assistant **stable** with the patches in `patches/`
  applied, rebuilt automatically as upstream releases. Patches are removed from
  this build when their changes are accepted upstream, so the add-on stays close
  to plain upstream while carrying the changes that are still local.
- **Audiobookshelf** — upstream's own image, wrapped as an add-on. Nothing is
  rebuilt; see [Audiobookshelf](#audiobookshelf) below.

Add it to Home Assistant under **Settings → Add-ons → Add-on Store → ⋮ →
Repositories**:

```
https://github.com/ollisulopuisto/music-assistant-patched-repo
```

## What is patched

The patches target the newest stable Music Assistant server and the frontend it pins; `version` in `music-assistant-upnext-test/config.yaml` says which one is published. Playlist paging and its server cache now come from upstream. This fork still adds numbered jumps in playlist order and letter jumps when sorting by name, artist or album.

| Patch | What it does |
| --- | --- |
| `patches/server/0001-up-next-queue-as-podcast.patch` | Surfaces the Pocket Casts Up Next queue as a podcast in the library, with resume positions, so an episode started on the phone continues on a speaker |
| `patches/server/0002-status-refetch.patch` | Uses upstream’s shared listing cache while reading the live resume point when playback starts |
| `patches/server/0003-show-notes.patch` | Gives episodes in the mixed browse folders their show notes |
| `patches/server/0004-library-first-letter-jump.patch` | Extends upstream’s letter offsets to audiobooks, genres, playlists, podcasts and radio |
| `patches/server/0005-recommendations-layout.patch` | Lets a `recommendations_layout.json` in the data directory hide Discover rows, put others first and, if asked, drop the ones the library offers itself |
| `patches/server/0007-loudness-analysis-can-be-disabled.patch` | Lets the builtin Loudness Analysis provider be disabled in Settings > Audio analysis (it was locked on). Disabling it stops the nightly scan and the pass during playback, at the cost of volume normalisation |
| `patches/server/0008-playlists-first-letter-test.patch` | Test only: pins that a first-letter jump filters the library playlists |
| `patches/server/0010-soloist-capture-silence-log.patch` | Logs what the Spotify Soloist capture was doing when it goes quiet for more than 5 s. Its test for the stall limits fails on purpose, and the build leaves that one test out |
| `patches/server/0011-now-playing-details.patch` | Sends the stream format and the artist image with the now-playing media, for the dashboard |
| `patches/server/0012-playlist-jump-by-artist-album.patch` | Letter jumps in a playlist sorted by artist or album |
| `patches/server/0013-dashboard-idle-close.patch` | Closes a now-playing dashboard on a Cast device once playback has been idle for a set time (30 minutes, 0 keeps it open) |
| `patches/server/0014-sleep-timer-boundaries.patch` | Lets the sleep timer stop at the end of a track, an album or a chapter |
| `patches/server/0017-dashboard-watch-shown-player.patch` | Times the idle close by the player the dashboard shows as well as the Cast device's own playback |
| `patches/server/0100-install-patched-frontend.patch` | Installs the locally built frontend wheel over the one upstream pins |
| `patches/server/0110-app-vars-from-data-dir.patch` | Reads private app credentials from the add-on data directory |
| `patches/server/0120-dsd-multichannel-pcm.patch` | Preserves multichannel PCM for capable players, standardizes six-channel PCM as 5.1(side), retains stereo output, and converts DSD to PCM |
| `patches/server/0121-dff-dsd-marker.patch` | Routes DFF and DST sources through the DSD buffer sizing path |
| `patches/server/0122-preserve-dsd-stereo-downmix.patch` | Keeps stereo downmix gain consistent when multichannel DSD passes through the shared buffer |
| `patches/server/0123-test-mpd-multichannel-config.patch` | Test only: MPD's high-resolution multichannel settings |
| `patches/server/0124-arriving-format-lighter-records.patch` | Lets 0120 read the stream format from stream records that lack a decoded format |
| `patches/server/0126-surround-buffer-preset-budget.patch` | Keeps surround PCM buffers within the host's buffer preset (64, 128 or 256 MiB) |
| `patches/server/0127-page-playlists-from-memory.patch` | Pages a long playlist from memory instead of rebuilding all of it for every page |
| `patches/server/0128-page-podcast-episodes-from-memory.patch` | The same for a podcast's episodes |
| `patches/server/0130-add-hvsc-provider.patch` | Adds browsing for HVSC, and plays the actual `.sid` files while sidplayfp renders them, with optional stereo widening |
| `patches/server/0131-install-sidplayfp.patch` | Builds the upstream sidplayfp v3 emulator with its SIDLite engine and installs it in the runtime image |
| `patches/frontend/0001-forbid-forms.patch` | Stops provider metadata rendering form controls (a feed-supplied `<form>` was a working phishing box) |
| `patches/frontend/0002-show-notes.patch` | Shows episode notes in the list subtitle and the fullscreen player, alongside upstream’s separate transcript control |
| `patches/frontend/0003-alphabet-jump.patch` | Connects additional library pages to upstream’s opt-in A-Z strip |
| `patches/frontend/0005-playlists-alphabet-jump.patch` | Shows the A-Z strip on the library playlists listing too (the server already supported it) |
| `patches/frontend/0006-playlist-page-jump.patch` | Numbered jump strip for a long playlist in its own order |
| `patches/frontend/0007-now-playing-details.patch` | Artist portrait, bigger artwork, stream format and lyrics on the now-playing dashboard |
| `patches/frontend/0008-now-playing-redesign.patch` | The dashboard's full-height layout, sharp artwork and fonts |
| `patches/frontend/0009-playlist-jump-by-artist-album.patch` | A-Z strip on a playlist sorted by artist or album |
| `patches/frontend/0010-sleep-timer-boundaries.patch` | The sleep timer choices of server 0014, and "finish within" a time |
| `patches/frontend/0011-dashboard-cover-lyrics-clock.patch` | Loads the dashboard cover once, and runs the lyrics clock only when there are lyrics |
| `patches/frontend/0012-plain-text-description-cache.patch` | Keeps plain-text descriptions instead of parsing them again on every row render |
| `patches/frontend/0014-page-jump-initialization.patch` | Sets up the numbered jump strip before its first use, with a test |
| `patches/frontend/0015-up-next-queue-order.patch` | Opens the Pocket Casts Up Next podcast in queue order |

Patches with an upstream pull request should be removed when that change is merged;
the next build will pick it up from upstream instead.

## Bundled credentials, and why Spotify needs a file

Upstream injects shared API credentials into its own builds at release time, from a
private repository. A build that is not upstream's does not get them, so
`app_var()` returns an empty string for every provider that relies on one:

```
spotify  qobuz  tidal  apple_music  deezer  lastfm_scrobble
lastfm_recommendations  theaudiodb  fanarttv  acoustid_lookup
```

For Spotify this is fatal rather than degraded. Its setup flow authenticates a
mandatory "global" session with `app_var("spotify_client_id")` *before* it offers
the developer-key step, so an empty value is a dead end - you never reach the
place where you would enter your own.

`patches/server/0110-app-vars-from-data-dir.patch` makes the server read
`/data/app_vars.json`, so **your own** credentials can live beside the rest of the
add-on data and survive rebuilds:

```json
{
  "spotify_client_id": "a client id from your own Spotify app",
  "lastfm_api_key": "your own Last.fm key",
  "lastfm_api_secret": "your own Last.fm secret"
}
```

Register the Spotify app yourself at developer.spotify.com with
`https://music-assistant.io/callback` as a redirect URI. It uses PKCE, so it needs
no client secret.

Two things worth knowing. The file is read once per process (`_read_json_map` is
cached), so **restart the add-on after editing it**. And it is plaintext, unlike
`settings.json`, which is encrypted - so it rides along in backups as written. A
Spotify client id is a public OAuth identifier and fine there; a Last.fm *secret*
is better placed in the Last.fm provider's own settings field, which is encrypted.

Do not put Music Assistant's own bundled keys in this file. They are shared
community credentials, rate-limited across every user of the project, and get
throttled or revoked when they are scraped - which breaks Music Assistant for
everyone, not just whoever copied them.

## How the build works

`.github/workflows/build-patched.yml`, daily plus manual dispatch, and
immediately on any push that touches `patches/`.

Daily because an upstream release fires no event here — the schedule is the only
thing that sees one, and a run that finds nothing new exits without building.

1. Resolve the newest upstream `x.y.z` release tag and the frontend version it pins
   (`scripts/upstream.py`).
2. Apply the patches to both trees and **run every test file they add or change**
   (`.github/workflows/test-patches.yml`), and build the frontend wheel.
3. Build the server wheel, build and push both architectures.
4. Join them under one tag.
5. Write the add-on's `CHANGELOG.md` entry and bump its `config.yaml`, which is
   what makes Home Assistant offer the update.

A pull request goes through the same test workflow against the same upstream release, so
one that passes should also build after its merge. Only an upstream release in between
can still get in the way.

The changelog is what Home Assistant shows in the update dialog, so it is
generated rather than written by hand: `scripts/changelog.py` names the upstream
release, quotes upstream's own notes for it, and lists the patches by reading
their subject lines out of `patches/`. A patch that gets merged upstream and
deleted therefore stops being claimed on the next build, with nothing to
remember.

Published as `ghcr.io/ollisulopuisto/ma-server-patched:<upstream>-upnext.<n>`,
e.g. `2.10.0-upnext.1`. The version says what it was built from, and sorts above
the upstream release it carries.

### When it breaks

It will, eventually — upstream reworks the Pocket Casts provider and a patch
stops applying. Two things are built in for that:

- **Nothing is published.** `config.yaml` is bumped in the last step, so a failure
  anywhere before it leaves the last good image installed and running. You are
  never handed a half-patched build.
- **An issue is opened**, labelled `build-failure`, reopened and commented on
  rather than duplicated. The workflow this replaced failed every night from May
  2026 onward and nobody noticed for three months; silence is the actual hazard
  here, not the breakage.

To fix: re-roll the failing patch against the release named in the run, and push.

## Notes

- The add-on's slug is still `music_assistant_upnext_test`, from when this was a
  throwaway test build. Renaming a slug is an uninstall and reinstall, so it stays
  as it is — the display name is what you actually see.
- `music-assistant-custom/` is the older "Music Assistant (Patched)" add-on, built
  for variable playback speed. That feature is in upstream now, so it is
  superseded; its nightly workflow has been removed. The folder is left in place
  so anyone still running it does not have the add-on vanish from their store.

## Audiobookshelf

A thin wrapper around upstream's published multi-architecture image
(`ghcr.io/advplyr/audiobookshelf`). No build step — the add-on's `version` is
simply the Audiobookshelf release it installs.

`.github/workflows/track-audiobookshelf.yml` keeps it current: daily, it finds
the newest strict `x.y.z` tag upstream, checks that tag actually serves **both**
architectures, and only then bumps `config.yaml`. Bumping the file is what makes
Home Assistant *offer* the update — the Supervisor never installs it by itself,
so the decision is still yours, it just stops being one you have to remember to
go looking for. A failure opens an issue and leaves the installed version alone.

**Why bother, when Music Assistant can read a filesystem directly?** Progress.
Music Assistant's Audiobookshelf provider both reports position back
(`on_played`) and subscribes to a socket that pushes changes the other way
(`on_user_item_progress_updated`). Two Music Assistant instances pointed at one
Audiobookshelf therefore share a single, live resume position. With a filesystem
provider, position lives in each server's own `playlog` table and the two
silently drift apart.

It is also far kinder to a remote link: Music Assistant talks HTTP to
Audiobookshelf, which survives Tailscale and a flaky connection in a way SMB
does not.

### Notes

- It listens on **13378**. Deliberately a real port rather than ingress: the
  point is for Music Assistant — including an instance somewhere else entirely —
  to reach it, and ingress only ever serves a browser.
- `CONFIG_PATH` and `METADATA_PATH` are pointed into `/data`, because that is the
  only directory an add-on keeps. The image defaults them to `/config` and
  `/metadata`, which would not survive a restart.
- Add your library under `/media/...`; the add-on maps Home Assistant's `media`
  and `share` directories.
- It does **not** give Audiobookshelf access to storage that Home Assistant
  cannot already see. A drive attached to some other machine still has to be
  mounted — Settings → System → Storage, or passed through to the VM.

## License

Apache-2.0, matching Music Assistant upstream; see [LICENSE](LICENSE). The
exceptions are patches to GPL projects, which carry their upstream's license:

- `patches/navidrome/`: GPL-3.0 (Navidrome)
- `native-mpd/patches/`: GPL-2.0-or-later (MPD)

