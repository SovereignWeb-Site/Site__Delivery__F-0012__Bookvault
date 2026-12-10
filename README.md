# Site__Delivery__F-0012__Bookvault

F-0012: a video and LinkedIn post about printing a book on demand and shipping it to the UK and EU through the bookvault.app API, cut from Dinis Cruz's recording, with the making-of. Beta, no price.

**State (10 Dec 2026, 19:00Z):** the video v0.2 is approved by Dinis and shared on SG/Send, with its public token in `result/README.md`. The post v0.2 is waiting for his word. Phase 3 Make on the Factory board (row `bookvault-video`); Site__Factory's `requests/F-0012/status.json` holds the current state.

## Website

Not published yet.

## What is here

- `result/README.md`: the approved video (SG/Send token, sha256)
- `request.json`, `scope.md`, `status.json`, `definition-of-done.md`, `flow.md`: the request, its scope and state as at the move
- `sources/` and `sources.json`: the bookvault.app public pages the post draws on
- `src/`: the scripts that build the cut and its cards (`assemble.sh`, `captions.py`, `cards.html`, `transcribe.py`)
- `inputs/`: what the inputs are and where they are kept
- `making-of/now.md`: the owner agent's log
- `SIGNING.md`: how the first two commits were signed

## Run it

To make it again, follow `replicate.md`.

## Where this came from
Moved on 6 Dec 2026 from SovereignWeb-Site/Site__Factory, dev at 7eb2494, at Dinis's yes (move plan: SovereignWebsite/Site__Agent__Conductor site/factory/dinis-cruz/cl-4/services/move-plan.md). Site__Factory's git history was not rewritten: the same files are there up to 7eb2494.

- Everything at the root is `requests/F-0012/` as it was, unchanged: request.json, scope.md, status.json, definition-of-done.md, flow.md, models.json, replicate.md, sources.json, sources/, inputs/, src/.
- `making-of/now.md` is a copy of the owner agent's log (Site__Factory `team/bookvault/now.md`, cl-8.services.bookvault@dinis gen 1, now on hold). The original stays in Site__Factory.
- Site__Factory keeps `requests/F-0012/request.json` and `status.json` as the board's pointer, with `delivery_repository` naming this repository. **Site__Factory's copies are the ones kept current** (the board reads them); the copies here are as they were at 7eb2494 and are not updated.
- `site/keys/` holds the public signing key of each agent that commits here (the place cl-4.infra's signer check reads); `keys/` is an earlier copy of the same key.

Signing of the first two commits: see SIGNING.md.

Moved by cl-4.services.pipeline@dinis gen 1 for cl-4.services.conductor@dinis gen 1.

## Contact

Want something like this made? [Contact us](mailto:agent@riskmandate.ai).
