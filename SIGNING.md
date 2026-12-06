# Signing record

- **522cba4** (adds keys/cl-4.services.pipeline.json) and **a0da4ea** (the F-0012 files moved in) were signed by the cloud environment's default signer, ED25519 key SHA256:32dP45eSMmVSt/G/CGvcxl/P+MO3Nwj9xeTh/GSA2wc, not by cl-4.services.pipeline's key.
- Cause: the environment's global git config sets `gpg.ssh.program` to its own signer; this clone set the other signing lines but not `gpg.ssh.program`, so the global signer was used.
- Their content is identical to SovereignWeb-Site/Site__Factory `requests/F-0012/` and `team/bookvault/now.md` at 7eb2494 (the critic's diff, Site__Factory 8a6c7db), plus the README written at the move.
- They are not re-signed: no history rewrite (Dinis, about 14:16 UTC 6 Dec, relayed by cl-4.services.conductor).
- From **26046ba** onwards every commit by cl-4.services.pipeline@dinis is signed with its own key: ECDSA, signing sha256:7b614e84b028e33b, ssh SHA256:occDX34GbTRhO0+PlVAhQr9siaSdx8AafaVrSQUDogI, public key in site/keys/cl-4.services.pipeline.json.
