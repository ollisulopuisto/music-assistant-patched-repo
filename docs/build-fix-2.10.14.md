# 2.10.14 patch compatibility

Failed run: https://github.com/ollisulopuisto/music-assistant-patched-repo/actions/runs/46147221303
Upstream:2.10.14, a7af18f396439d2557a64c4d192b06c8ea56e6d7.

Patch0013 expected the old single CAST_TYPE_CHROMECAST import. Upstream also
imports CAST_TYPES now. Its unchanged context no longer matched. Preserve the
new import in the patch context, without altering the idle-close implementation
or dropping upstream's cast-type handling.

Failing-first: applying patches0001-0013 to the exact upstream tree failed at
0013before the change, matching the Actions log. After the change all server
patches apply in publish order. Python3.14 compiles the complete patched server
and tests.42repository regression tests pass, including an isolated run of the
8real patched idle-timer tests. The new check also verifies both upstream import
names survive and later0017watched-player wiring applies.

PR checks are read-only, no images/tags/config publication and no secrets. They
pin the failed upstream tree for reproducibility, not as a replacement for the
publish workflow's latest-version check. Full installed server/provider/stream
suites and image builds remain the publish workflow's gate, not claimed run
locally. No device or Cast receiver was exercised.

Overlap check: main2fabc68and recent PR43fixed a different2.10.12patch. No open
PR duplicated this fix. Own adversarial review traced0013through0017and the
publish workflow: patch semantics unchanged, later patches apply, CAST_TYPES
still used by upstream. Merging this patch-path change automatically starts the
existing add-on publish workflow, so merge is held for explicit approval.
