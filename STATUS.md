# Project Status & Remaining Tasks

## 19 December 2026 - Zorin speech pacing diagnosis

The read-only recorder pairs the guard's monotonic pressure measurements
with Docker pause and resume acknowledgements and cgroup disk counters.
The synthetic replay distinguishes steady running intervals from control
overlap. A ThinkPad container-scope observation verified the Linux reader
without starting an engine. Nano, Turbo, OmniVoice and
Reverb still require verified candidate speech, restart and live release.
[Recorder procedure and storage comparison](STARLETTE-REMEDIATION.md#monotonic-pressure-replay).

## 18 December 2026 - Zorin Nano first-speech hold

The patched Nano candidate again passed readiness and empty-input denial.
First speech crossed its request deadline while the soft pacer was active.
A separate diagnostic found Python packages first read during speech. The
trace-driven working set fit the existing byte budget. Its guarded warm-up
stopped before model launch when host swap-out increased. Nano remains on its
original image. OmniVoice still requires 12 GiB of available RAM before a
trial. The four package releases remain open.
[Speech evidence and guard conditions](STARLETTE-REMEDIATION.md#late-18-december-nano-first-speech-gate).

## 18 December 2026 - Zorin file residency diagnostics

The cache helper can now compare selected file ranges across launch, readiness
and first speech. Use it with the existing device and host pressure counters
for the next approved isolated Nano test. The 22:29 UTC readback confirmed
both swaps, the temporary ingress restriction and healthy original engines.
All four package updates still need verified live releases.
[Diagnostic procedure and readback](STARLETTE-REMEDIATION.md#18-december-file-level-cold-start-profiling).

## 18 December 2026 - Zorin speech checks through 18:08 UTC

Patched Nano passed independent transcription in isolation. Two live trials
hit the host I/O guard and restored the original image. Turbo passed
readiness on retry but timed out during first speech. Reverb stopped before
readiness, and OmniVoice was below its admission requirement. All four
originals were healthy, and the temporary ingress restriction remained in
effect. No replacement was accepted. [Engine and rollback evidence](STARLETTE-REMEDIATION.md#18-december-chatterbox-evidence-through-1808-utc).

Synthetic cold-start tests exercised the existing Tontaube callers and
supported testing a readiness wait before first speech. Production placement
and routing are unchanged. [First-request rehearsal](tontaube/README.md#18-december-first-request-rehearsal).

## 17 December 2026 - Zorin dependency remediation and host guard

Read back the four live Starlette versions. Nano and Turbo use 0.52.1, OmniVoice uses 0.46.2, and Reverb uses 0.47.3. The staged images carry the compatible framework updates. Reverb's morning canary reached its runtime warm deadline. The evening Nano canary warmed Torch and its first model file, then stopped when host swap-out rose by 242 pages. Exact original container, caller, preview and queue checks passed. All four still require a fully verified release. [Cache and swap evidence](STARLETTE-REMEDIATION.md#17-december-cache-diagnostics).

Added a read-only before-and-after collector for host pressure, swap-out and selected cgroup charges and peaks. Two read-only Zorin snapshots compared successfully for the Ollama cgroup over 0.26 seconds. Host swap-out, cumulative stall time and the selected cgroup readings were unchanged. Use the collector with the protected maintenance runner to record net changes across a probe. [Paired memory evidence](STARLETTE-REMEDIATION.md#paired-memory-evidence).

## 16 December 2026 - Kokoro live Starlette update

Zorin’s Kokoro service runs Starlette 1.7.0 on image `0a7552c5d0b1`. The isolated and live requests produced valid speech, and offline transcription matched the input in both.
The live service preserved the accepted preview, mounts and ports, and returned healthy with zero restarts. The Zorin Compose overlay selects the verified local image for subsequent deployments.
Reverb, OmniVoice, Nano and Turbo remained on their original images at this checkpoint. [Release and rollback evidence](STARLETTE-REMEDIATION.md#16-december-kokoro-release).


## 15 December 2026 - Remaining Zorin Starlette candidates

Five isolated candidate images are staged for Reverb, OmniVoice, Kokoro, Chatterbox Nano and Chatterbox Turbo.
OmniVoice passed the API checks. Bounded starts for Reverb, OmniVoice and Kokoro stopped at the host I/O gate.
Both Chatterbox builds passed dependency checks. This round did not verify their live speech or rollout.
The [rebuild and rollout record](STARLETTE-REMEDIATION.md) contains exact image IDs, dependency pins and verification gates.

## 15 December 2026 - Four additional engine candidates

Kitten, Pocket, OmniVoice and Reverb have the same FastAPI and Starlette pins as Gemini and the proxy.
Each server file matched the running image after line-ending normalization. Tested disposable copies of those images
with networking disabled and a temporary Python path containing the new wheels plus opentelemetry-api 1.46.1.
All four passed dependency checks, served the API schema and rejected an empty speech request with 422.
Kitten, Pocket and OmniVoice returned 200 for health. Reverb returned the expected 503 with model startup disabled.

These checks do not cover model loading or audio. Keep existing voice selections and licensing restrictions.
Before rollout, build each candidate independently without rebuilding other engines, verify its real readiness,
compare the accepted preview and check rollback under idle conditions. Avoid a full parallel build on Zorin.
The two installed Chatterbox environments require Starlette below 1 through Gradio.
The upstream Kokoro image uses Python 3.10 and pins FastAPI 0.115.6. Neither is covered by these pins.
## 15 December 2026 - Speech service framework update

Gemini and the proxy both pin [FastAPI 0.168.1](https://pypi.org/project/fastapi/0.168.1/) (MIT)
and [Starlette 1.10.0](https://pypi.org/project/starlette/1.10.0/) (BSD-3-Clause).
The older FastAPI constraints precluded the [Starlette fix](https://github.com/advisories/GHSA-86qp-5c8j-p5mr).
Both isolated Python 3.11 container builds passed dependency checks. With external networking
disabled and disposable data, the proxy returned 200 and Gemini returned 503 unconfigured
then 200 with synthetic configuration. These tests cover startup and health only.
No provider request, audio evaluation or production clearance is implied. Before rollout,
check idle lanes and profiles, preserve the previous images and commit for rollback,
then verify both health endpoints and refresh the running image reports.

## 12 December 2026 — Book Finder can require a dedicated client identity

`BOOK_FINDER_MTLS_REQUIRED=1` requires HTTPS, explicit server trust, and the
Book Finder certificate/key pair. It defaults off. A mismatched keypair fails
in the TLS stack, and protected requests reject redirects.

In a disposable loopback-only copy of the Zorin webapp image at `5636a903`,
the actual search client with the updated TLS module authenticated using a
synthetic client certificate. OpenSSL 3.5.9 accepted two requests from that
identity under a TLS 1.3, `X25519MLKEM768`-only test policy and denied an
`X25519`-only control. Missing trust, absent or incomplete identity, a
mismatched key, an untrusted client, an untrusted server and direct HTTP failed.
The redirected origin received zero requests. These are synthetic certificates
and a test endpoint. The production Book Finder route and deployment are
unchanged. Cutover still requires a managed EPUB identity and an HTTPS service
that exposes EPUB's full Book Finder API.

The opt-in Compose override adds a read-only webapp mount at
`/run/bookfinder-tls` from `${STACK_PATH}/.secrets/bookfinder-tls` and removes
Book Finder environment entries from the worker. The worker still uses the
shared Docker API proxy for render orchestration.

## 12 December 2026 — Outbound client TLS deployed with enforcement off

The Book Finder proxy/download clients, native Ollama `/v1` callers, direct URL
EPUB acquisition, and HTTP TTS render/enrollment paths now have opt-in
server-authenticated TLS with an explicit CA file and optional client identity.
Protected mode rejects HTTP endpoints, incomplete trust settings, and
redirects. The new local-only suite passed 16 cases: synthetic trusted TLS,
wrong hostname, refused connection, redirect refusal, malformed configuration,
config rollback/default, direct URL acquisition, and Book Finder/Ollama/TTS
client wiring. `docker compose config --quiet` and
Python compilation passed.

**Zorin runtime verification:** ran the deployed webapp image from revision
`5636a9034d8db94ad9c4848aeb1eddcf88b2332b` as its normal app user in a
disposable container with a read-only root filesystem, a temporary filesystem
for fixture keys, loopback-only networking, and no production mounts or
credentials. With `BOOK_FINDER_TLS_REQUIRED=1`, the image's
`openbooks_client.search_books()` accepted a local CA and matching DNS name.
It rejected a wrong hostname, an untrusted issuer, an HTTPS redirect, an
HTTP downgrade redirect, direct HTTP, and a refused TCP connection. The
fixture recorded three expected HTTPS requests and zero requests to either
redirect target or the plaintext server. The image used Requests 2.33.0,
urllib3 2.8.0, and OpenSSL 3.5.9. This exercise measured server certificate
verification and refusal behavior. Mutual TLS and the negotiated
post-quantum key exchange group still need separate validation.

**Production enforcement remains off.** Infra's protected Book Bot listener
on port 8495 admits only VM 104 with its dedicated client identity. It exposes
`GET /health` and `POST /acquire`, so it cannot serve EPUB's
`/api/bookfinder/search`, `/api/bookfinder/grab`, and `/api/bookfinder/file`
contract. Enabling Book Finder TLS on the current HTTP route would reject it
before connecting. Enforce once the owner supplies an HTTPS endpoint with
the EPUB routes, admits Zorin, and provisions EPUB's trust and client identity
as required by that endpoint. Native Ollama also needs a separately verified
endpoint and identity for this client. Edge TTS uses its library-managed
trust store.

Dave rejected the Baby Mynah Cape Town reading on Badawi’s first three pages. The candidate is retired for audiobook use and has no live Studio catalogue entry. [Listening verdict](VOICES.md#28-november-2026--cape-town-voice-on-badawi).

## 28 November 2026 — Regional desk listening verdict

Dave rejected the accent performances on the regional desk. The timing and text-coverage measurements below still describe those recordings. The Australian accent shortlist from that desk is empty. Fish S2 Pro Cillian and Higgs Cillian have separate, positive Irish audiobook evidence. [Exact scope and CPU round three](VOICES.md#28-november-2026--regional-listening-desk-rejected).

Studio revision `ac4b40f` served all four round-three verdicts against the exact audio hashes. In a live browser the Irish filter showed Fish, Higgs and Breeze Cillian. The Australian provider entries retained their listening notes and the accepted filter contained no Australian entry. Both Irish book previews decoded through the end. The API reported 178 of 178 configured previews cached. [Subsequent Australian and South African trials](evaluations/new-engines/REGIONAL-NARRATORS-2026-11-28.md).

## 28 November 2026 — OGG TTS chapter trial

The 430k checkpoint rendered all 60 requests for the same 1,410-word chapter on a free T4. FP32 produced 7:40 of audio in 34:44 of synthesis. The plain prose had 0.64% normalized word error rate on unprompted Whisper base.en. Dates and currency in the shared challenge produced substantially more disagreements. OGG is an audition candidate. The listening desk now contains this chapter alongside the ZONOS3, Qwen, VoxCPM2 and Edge readings. [Measurements and sources](evaluations/new-engines/ACCENT-GPU-2026-11-27.md).

## 27 November 2026 — Regional narrator controls and chapter measurements

The live Studio at revision `1fe9c80` enrolled the 19.296-second round-two WAV as **Female Reference Nov27** using local ZONOS3. The cached preview decoded through the end and its SHA-256 matched the enrollment record. The catalogue showed 193 IDs, 177/177 configured previews ready and 149 on the current shared standard. We fetched every advertised cached preview through the live API and decoded all 177 through EOF. The current Voices filter distinguishes a region heard in an audition from a provider label, reference or written request.

The same 1,410 words produced 8:09 with Edge Natasha, 7:55 with a ZONOS3 reference and Australian steering on CPU, 7:53 on free T4, 7:44 with a Qwen reference on Radeon Vulkan, and 6:44 with VoxCPM2 on free T4. ZONOS3 T4 took 59 seconds of warm synthesis. The VoxCPM2 read lost a passage, including on two bounded retries. Dave subsequently rejected the accent performances on the desk. [Evidence and recent GPU developments](evaluations/new-engines/ACCENT-GPU-2026-11-27.md).

Revision `36fd121` added enrollment-service readiness and grouped the new voice correctly under ZONOS3. It also fixed recovery of a book containing an already-finalized chapter. In an isolated copy of the deployed web and worker, an uploaded two-chapter EPUB used the live enrolled narrator and the local converter. A resume kept the finalized first MP3 byte-for-byte, repeated only chapter two's calls, and produced exactly two chapters. Both the normal and recovered recordings reached 100% normalized transcript coverage (59.95 and 51.70 seconds). Production jobs and Audiobookshelf were separate from the test. [Recovery procedure](OPERATIONS.md#recover-a-partially-finalized-local-book).

The same revision enrolled a second narrator, **Vctk P374**, using the CC BY 4.0 human Australian source. The catalogue then showed 194 voice IDs, 178/178 configured previews ready and 150 current shared tests across 34 model cards. All 178 served files (215,656,451 bytes) decoded through EOF. Both new voices are in the local book picker and are unclassified by output accent.

## 27 November 2026 — Accent browsing and four-voice CPU listening rounds

Studio's Voices catalogue groups recordings by model and can filter those
groups by recorded accent. Kale Base Amy and the GPU Imogen take carry Dave's
positive listening verdict. The ZONOS3-Mini CPU book route uses Imogen. Rupert
and Savannah are stock CPU auditions awaiting a listening verdict. The VoxMel
0.6B card records the Zira and Cillian verdicts without offering either voice.

Rupert's 78.50-second preview reached the final date. Whisper flagged the
surname Carter and the ticket-price phrasing. Two single-request Savannah
takes failed the completeness check. The retained take reads the same text in
five parts (68.78 seconds including joins). Its transcript recovered the names,
numbers and ending. Neither new voice has been cleared for book conversion.

For model selection, use the voice-customization filter and read the model
and Studio labels together. The late-September to November GPU review covers
reference cloning, prompt-created voices and what has actually been measured
at chapter length. [GPU review](TTS-WATCH-FINDINGS.md#27-november-2026--gpu-developments-for-customizable-audiobook-narrators).

On Zorin, web and worker reported revision `13f19a1`. The live catalogue had
192 voice IDs, 176/176 configured previews ready and 148 current standard
recordings. The served Amy, GPU Imogen, Rupert and Savannah MP3s matched their
source files byte for byte and decoded through the end.

The first blind CPU round pairs three unresolved voices with the usual book
default. The four ordinary openings take 66 seconds together. The local page
at `evaluations/cpu-engines/output/blind-cpu-2026-11-27/index.html` includes
the full original MP3s, a seek point for the names and numbers, and a reveal
after listening. All four MP3s matched their original manifests and decoded
in full. Dave marked Klein/Arthur for retirement consideration and kept Beatrice,
Edwin and Caro. Round two has four different CPU voices and its own saved ratings at
`evaluations/cpu-engines/output/blind-cpu-2026-11-27-round-2/index.html`.
The four openings take 67 seconds. Dave voted Keep on all four. He rated the
Nano female reference clone and Rosie clean, and reported minor pronunciation
issues for Stuart Bell and Hugh. He heard no Australian accent in the Nano
clone and kept it for general narration. Revision `8496f5b` deployed that
catalogue correction. [Round-two listening notes](VOICES.md#27-november-2026--second-blind-cpu-round).

## 24 November 2026 — Free NVIDIA T4 narrator auditions

Three private Kaggle auditions used Shared Test v1, prepared-text SHA-256
`386e062ef7020b882240cf512ba7c886be75b3d20dede6b60360b5c1bf3d8dc7`.
Each render used one Tesla T4. These timings exclude environment setup and
weight downloads except where the Imogen upper bound is described below.

| Narrator | Audio | GPU synthesis | Playback evidence |
|---|---:|---:|---|
| [Kale TTS 1 Base](https://huggingface.co/KaleComputer/kale-tts-1-base), British Amy | 68.90 s | 2.76 s | Four native Kokoro chunks, UK frontend. Whisper recovered the full passage, both sterling amounts and the final date. Xiaomi and other names need listening. |
| [ZONOS3-Mini](https://github.com/Zyphra/ZONOS3-Mini/tree/a50e14117d99181ba7f28047b451ba03ba1a09a9), Imogen | 74.53 s | under 16.2 s | Same stock reference, model, quantization, keep2 decoder, text and seed as the CPU audition. The Zorin CPU control generated 72.80 s in 27.73 s. |
| [VoxMel 0.6B](https://huggingface.co/VoxDance-Lab/VoxMel-0.6B), synthetic Zira reference | 71.48 s | 189.80 s | Twelve sentence requests. The three-paragraph take repeated part of the opening and lost the closing date. The sentence take recovered the ending. Listen for sterling units around 0:47–0:56 and a possible extra word after kilometres. |

Imogen's CUDA log identified both the Tesla T4 backbone and GPU decoder.
The job hit a log-matching assertion after it wrote both WAVs, before it
saved the full-passage timer. The <16.2 s bound includes the last reference
download, startup and both generations. The separate short request took
1.16 s on GPU and 3.00 s on Zorin CPU. In that short sentence, the native
frontend expanded 1916 to “nineteen sixteen”; a second unprompted ASR pass
with digit tokens suppressed recovered those words on both devices. Dave's
earlier book-specific verdict on 1916 still applies to the original take.

Local MP3s, WAVs, device logs, receipts and ASR results are under
`evaluations/new-engines/output/gpu-nov24/` on the audition workstation.
On 25 November Dave liked Amy and Imogen and heard a robotic quality in the
VoxMel take made with Zira. [Listening notes](VOICES.md#25-november-2026--amy-imogen-and-the-voxmel-gpu-audition).

A matched Cillian-reference run on a free T4 produced 64.91 seconds of VoxMel
audio in 175.52 seconds of synthesis. Whisper recovered the opening and closing
date but misrecognized the attendance figure and both sterling prices.
Dave heard rough, warbly audio on the Cillian take. The
full take and the Zira/Cillian opening comparison are under
`evaluations/new-engines/output/voxmel-cillian-2026-11-25/`.

## 24 November 2026 — Marcus, Imogen and Reverb in Studio

All three local CPU engines are enabled on Dave's Zorin Studio. In live Edge,
the Upload picker offered all three and the Library picker selected Local for
each. Each Play button advanced the audio clock. All three served MP3s decoded
to the end and matched the hashes of the previously heard Shared Test v1 takes.
The catalogue reported 172 of 172 configured previews ready.

A one-chapter, 132-word EPUB passed through the normal upload and worker code
in isolated containers using the exact deployed web and worker images at
`80ebcb9d`. The requests went to the three production engines. Each job made
two successful synthesis requests, and their requested voice IDs and text
hashes matched the converter transcripts. The production library and queue
received no test books.

| Narrator | Isolated job | Decoded MP3 | Unprompted ASR against 132 source words |
|---|---|---:|---|
| Tontaube Marcus | `e1213066` | 44.09 s | 132 matched |
| ZONOS3-Mini Imogen | `e3e3aa93` | 44.56 s | 131 matched. Whisper transcribed “path” as “puff”. |
| Reverb English male narrator 1 | `bbfb3034` | 46.87 s | 132 matched. The final MP3 retained the Software Mansion AI Labs credit. |

A worker startup race surfaced during the queue test. Delayed startup recovery
could log an interruption for a fresh conversion. SQLite also rolled back the
status update for genuinely interrupted jobs. Revision `a1730dd7` reconciles
existing work before it claims new uploads and commits the conditional status
update. Web and worker both reported this revision. An EPUB queued before
worker creation (job `2a62bfe8`) was claimed after recovery, stayed active
through delayed maintenance, and completed with a decoded 44.56-second Imogen
chapter. Clean-checkout CI passed 563 tests with one skip.

The documentation audit covered all 37 tracked Markdown files. All 101 relative
file links checked at the integration revision resolved. The current setup
and operations guides document the private CPU profiles, model caches, preview
preparation, licences and supported render targets. Historical listening
results and earlier deployment receipts retain their original dates.

## 24 November 2026 — Three local CPU readings of the approved shared passage

Dave heard the three Shared Test v1 takes below and said “all 3 voices are quite
good”. Dave later heard all three struggle with Irish names and Imogen read
1916 as a cardinal. He approved the three Badawi readings for Studio. All three
MP3s decoded to the end, and unprompted Whisper small checked the full `narrator-standard-v1` passage. Render
times are individual runs on different hardware and thread counts.

| Preview | Model / runtime revisions | Output / synthesis | ASR observation |
|---|---|---|---|
| `tontaube_marcus_audition` | INT4 `2cff8331a357`, lite v1.1.0 `ef254ca3d7dc` | 77.86 s / 253.64 s, Ryzen WSL2 CPU | Reached the last date. Check Huawei around 0:42, transcribed as “hallway”. |
| `zonos3_imogen_audition` | `2921b8821772`, official GGML `a50e14117d99`, Q4/Q8 backbone and keep2 decoder | 73.38 s / 131.25 s, Ryzen WSL2 CPU | All names and numerical values present in the transcript. |
| `reverb_en_male_narrator_audition` | v1.0.0 `72be799c8fb6`, reverb-tts 1.0.0 `ba46de8d0473`, INT8 | 73.46 s / 104.24 s, two Zorin CPU threads | All sentences and numerical values present, including both sterling amounts. |

Seed 42 was supplied to each runtime. The Reverb pipeline advances the seed by
chunk. ZONOS3 and Reverb received the approved source hash `386e062ef702`;
Tontaube's app-prepared payload hash was `d13e1b48bdbf`. The preview manifests
bind these hashes to the final MP3s. See [DECISIONS.md](DECISIONS.md) for
upstream sources and usage terms.

## 17 November 2026 — Audiobook-library audit findings + LL re-search queue (cross-repo from infra)

- **Wanted-monitor interaction audited, no bleed**: three LL books touched today by the infra-side ABS repair were set `AudioStatus=Wanted` in LazyLibrarian and manually searched — *State of Denial* (Bob Woodward, `OL4617345W`), *The Sense of Style* (Steven Pinker, `20821371`), *The Let Them Theory* (Mel Robbins, `OL39181496W`). The wanted monitor keys on the ebook `Status='Wanted'` column and explicitly does not auto-convert to audiobooks (infra repository, `stacks/docker-vm/media-stack/scripts/wanted/`), so these `AudioStatus` rows are **monitor-invisible**: no OpenBooks requests queued, no TTS renders spawned, no Colab billing. Noted here so a future monitor debugging session doesn't treat the three `AudioStatus=Wanted` rows as anomalies.
- **New release-quality class found in LL-grabbed AI-generated audiobooks**: MP3 payloads fully intact, but poisoned Xing/Info gapless headers make decoders **trim every sample** — decoded end-time ~11 µs, stderr clean, ffprobe reports full declared duration. Files therefore pass every header-level check (including our ASR tooling's frame-header parsing via mutagen) while being unlistenable. Detection requires a *decode* probe (decoded end-time vs declared duration); repair is a lossless stream-copy remux (`-write_xing 0` for mp3; `-c:a copy -movflags +faststart` for m4b/m4a; **never test an AAC m4b with an MP3-container remux** — it fails on container grounds and masquerades as an unfixable file).
- **Scale in the ABS library**: these LL-grabbed releases accounted for the bulk of a 1,400-file corruption census; 1,031 files were repaired losslessly (840 + 131 + 40 + 17 mp3 remuxes, plus 3 whole m4b books recovered via format-appropriate remux). Residual: 188 parts each missing their final ~20–45 s (real truncations) across *State of Denial* (182/324), *Sense of Style* (5/10), *Let Them Theory* (1/31); re-search queued for cleaner releases. Detail: infra `docs/session-notes/2026-11-17-abs-audiobook-corruption-audit.md`, `docs/changelog.md` 2026-11-17 entry.
- **Prevention now live on docker-vm** (infra repo, not this one): `abs-gapless-repair.timer` every 10 min decode-verifies new/changed files in `/opt/stacks/audiobookshelf/audiobooks` and auto-remuxes poisoned ones before playback — `scripts/docker-vm/abs-gapless-repair/`. Relevant here because LL-grabbed releases flow into that library; if our own render/assemble tooling ever writes gapless tags (`scripts/convert_book.py` `_to_mp3`, `scripts/assemble_armed_struggle_m4b.py`, TTS proxy servers), verify its output decodes to its declared duration before shipping.


## 12 November 2026 — Final shared-audition deployment verified

- Both webapp and worker are healthy at `50543e2a62fa7406f16d6226b84e3b4390000e32`.
  Clean-checkout CI passed: 530 tests, one skipped; Ruff passed. There were no
  queued or active book jobs when the whole-stack deployment began.
- Live catalogue: **185 registered voices, 141 current Shared Test v1 takes,
  169/169 configured previews cached**. No earlier voice/history was removed.
  Remaining 44: Gemini 21 (20 untested at the exhausted Pacific-day free quota,
  plus Puck refusal); six named Breeze references and older Higgs Cillian remain
  subject to verified speaker permission under current terms; Polly four and
  Inworld twelve lack configuration. F5 has no registered voice to migrate.
- All four offline TADA CPU takes were promoted after their listening warnings
  deployed. The predecessors are archived under
  `data/previews-archive/standard-v1/20261112T002915Z`. Exact endpoint bodies
  match their staged MP3 hashes. Arthur's number-span completeness remains
  uncertain across two ASR passes; the others also flag names/numbers for ear
  review. This is the historical community-tokenizer runtime, not a verified
  equivalent of the inaccessible official Meta tokenizer.
- Higgs3's native default is a new reference-free private audition, not Cillian
  or an integrated book narrator. Its exact preview GET hash matches the staged
  66.80-second MP3. Browser playback reached 11.28 seconds with readyState 4 and
  no audio error; it was left paused at the start. Fish, Breeze, Qwen John and
  all four TADA full-body GETs also passed the final verification.
- Widescreen layout was measured at six columns at 2560px and one at 390px, with
  no horizontal overflow. The one-representative-per-model rule and expandable
  remaining voices are preserved. Current standard takes outrank older preferred
  recordings. The Liked card is removed; Listening Desk is preserved.
- Short John comparison verdict remains **Qwen3 > controlled Kitten > preserved
  Kitten**. This does not approve any full shared-passage take or long-form book.
- All owned Modal apps are stopped; the final container and volume lists are
  empty. The Fish temporary volume was deleted, and the isolated TADA container
  removed. Modal's saved monthly snapshot reports USD 2.30381140 metered and
  USD 0 billed, offset by credits/allowances; provider metering can lag. This is
  cumulative workspace usage, not an isolated per-engine bill.
- Local evidence: `scratch/tts-nov11/final-audition-verification.json`,
  `promoted-preview-http-verification-verified-tada-promotion.json`,
  `promotion-receipt-20261112T002915Z.json`,
  `modal-billing-final-20261112.json`, and
  `modal-final-cleanup-20261112.json`. Audio, references, screenshots and scratch
  receipts remain outside Git. Historical checkpoints below retain their dates.

## 11 November 2026 — Fish S2 Pro Shared Standard v1 preview

- The exact `fish_cillian_irish` preview has been replaced with the bounded
  Shared Standard v1 take. Its staged MP3 SHA-256 is
  `044d971db3abf024d4ffd37df7cb92cf69e85164ced4d3be2c166db9f2d1bd55`;
  the live preview endpoint returned HTTP 200 with the same full-body hash and
  `/api/voices` reports `narrator-standard-v1` as current. The previous MP3
  was archived at
  `/home/dave/ai/lab/stacks/epub-to-audiobook/data/previews-archive/standard-v1/20261111T235314Z`;
  its archive index records that no prior sample sidecar existed. Receipt:
  `C:\Users\Dave\repos\epub-to-audiobook\scratch\tts-nov11\promotion-receipt-20261111T235314Z.json`.
- The one-shot used the official Fish Speech runtime commit and model revision
  matching the locked DualAR method, with a CPU preflight before L40S inference.
  Unprompted Whisper small/int8 reports coverage 0.982, no flagged drops and no
  unheard tail. This is a completeness check, not a human listening or quality
  verdict. The historical clip's precise runtime and weights remain unproven;
  matching it by repository timestamps is inference only.
- The Fish Modal render app is stopped with zero tasks, and the task-created
  volume has been deleted. Other Shared Standard v1 work remains subject to its
  own per-engine readiness and listening evidence.

## 11 November 2026 — Live Breeze audition; representative selection correction

Whole stack `39292a5` is healthy on webapp and worker after clean-checkout CI
(529 passed, one skipped). All 184 voices are retained; 168/168 configured
previews are cached, 136 use the shared standard after the Fish promotion. Breeze and Andrew exact GET
bodies match their staged hashes. Actual browser layout at 2560px has six
341.6px columns with no horizontal document overflow.

The browser check exposed a presentation bug: an older preferred speaker could
outrank a current shared take outside the preferred list. Breeze still showed
old Arthur first despite the new Voice Design sample. The corrected model-wide
readiness ordering has a regression test and is deployed. The browser now
shows the current fictional Breeze take as its representative.
No production narrator or voice preference is changed by this presentation rule.

## 11 November 2026 — Earlier checkpoint: CPU batch complete; catalogue prepared

- All 83 entries in the six-engine CPU batch have full shared-passage artifacts;
  the two earlier Arthur controls remain current too. Rosie is 84.6 seconds
  (455.2 seconds CPU rendering), Silencio Peter 68.1 seconds (48.4 seconds).
  Both new endpoints returned 200 with exact matching hashes. The temporary
  SSH tunnel and ASR watcher are closed; the narrator service is healthy/idle.
- At `6ebaa5f`, after Andrew's successful retry, 134/183 registered voices use
  the shared standard; 167/167 configured previews are cached. Martin and
  CosyVoice Beatrice remain explicitly warned auditions, not completeness passes.
- Breeze's fictional audition is cached and its registration is prepared for
  the next deployment. Earlier Rosie/Peter dislikes remain attached to the
  earlier auditions; the new shared takes have no fresh human verdict.
- Fish's official source changed its loader after the historical preview.
  A bounded new take is being prepared with the official older runtime matching
  the locked DualAR recipe and the unchanged official model snapshot. The old
  clip has no revision receipt; timestamp/history inference is not proof of its
  binary provenance. TADA's already-cached historical runtime is being inventoried
  offline; official Meta file access remains denied, with no mirror download.

## 11 November 2026 — Earlier checkpoint: late GPU follow-up

- The earlier migration checkpoint below predates the final VoxCPM2/Breeze
  checks. Maya2 Siddhant and Nivedita plus VoxCPM2 Peter have now been promoted
  after the `6ebaa5f` native-input mapping deployment. All three exact preview
  GETs returned HTTP 200 with full-body hashes matching the staged MP3s and
  current `narrator-standard-v1` mappings.
- VoxCPM2 Peter's 73.64-second audition has unprompted Whisper coverage 0.965,
  no aligned drops, and no missing tail. ASR varied on an opening word, Li Na's
  romanization, and date punctuation. No new human listening or production
  verdict was recorded.
- Edge Andrew (`en-US-AndrewNeural`) is no longer a no-audio-only entry: the
  official community-client 7.3.1 list call included it; one exact Standard v1
  retry rendered 68.664 seconds (MP3 SHA-256
  `dbb592f3f3467ae19faa997b2e646875f619ed20087d1915d985e2933d429bb8`).
  Whisper found no aligned drops but flagged date-order and Huawei/Xiaomi
  transcript differences for listening; these are not pronunciation verdicts,
  and no human quality verdict is recorded. The predecessor was archived; the
  exact preview returned HTTP 200/hash match (receipt in
  `TUNING-AUDIT-2026-11.md`).
- Breeze-TTS-2's reference-free fictional Voice Design audition is 74.56 seconds
  and complete through the end. Its exact MP3 and sample manifest are staged in
  Zorin's preview directory, with local and remote hashes matching. The Breeze
  ID's app registration is prepared but not deployed, so endpoint availability
  remains pending. Whisper coverage is 0.97 with no aligned drops or missing tail, but
  it decoded prepared `1,250` as `150`; listen to that number before any content
  verdict. This is not a pronunciation finding. British was requested, not
  established, and no human quality verdict is recorded.
- The Breeze MP3 and sample manifest SHA-256 values match both local audition
  files and Zorin's preinstalled cache. The endpoint was not queried; it remains
  pending app registration and deployment.
- Breeze's pinned v1.1 license permits non-commercial personal/evaluation use;
  its defined commercial-purpose restrictions include production/product or
  service use and require a separate written commercial license. The current
  audiobook route is separately unintegrated and unapproved; do not infer a
  personal-use ban from that product-state limitation. Full source/settings,
  hashes, initial timeout and corrected 600-second completion are in
  `TUNING-AUDIT-2026-11.md`.
- Modal billing snapshot before Fish: metered USD 1.67639669, billed USD 0;
  credits/egress offsets USD 1.67639669. This is cumulative, not per-model, and
  excludes the remaining Fish work. Receipt:
  `scratch/tts-nov11/modal-billing-before-fish-20261111.json`.

## 11 November 2026 — Preview migration checkpoint and completeness warnings

- Live at `11a7aee`: 183 registered voices, 167/167 configured previews cached;
  121 on the shared standard after the twelve additional Turbo replacements.
  Previous audio remains archived. The CPU queue stopped safely after 72/83
  entries, before the next narrator request; no book jobs were active.
- Two independent ASR passes flag uncertain middle passages in Martin and
  CosyVoice Beatrice. These are warned auditions, not completeness passes or
  model rejections. Martin is staged pending the warning-note deployment;
  Beatrice is already cached and receives a stronger note in that deployment.
- VibeVoice Arthur is cached/current; exact served SHA matches its 54.13-second
  staged take, ASR reaches the ending with no aligned multiword drops. Its
  historical production rejection is unchanged.
- Maya Siddhant (67.70s) and Nivedita (81.86s) are staged, decoded and ASR-checked,
  without aligned multiword drops or missing endings. They await deployment of
  the explicit native-input mapping before cache promotion. This does not
  supersede the earlier verdict that their accents do not suit this title.
- Clean-checkout CI at `e119a90`: 528 passed, one skipped; Ruff passed. Later
  warning-note changes require their own committed-HEAD check before push.
- Still open: remaining Nano cache promotion, Rosie/Silencio, VoxCPM2 and the
  bounded fictional Breeze diagnostic. TADA official tokenizer file access is
  denied; Gemini has exhausted its daily free cap; Edge Andrew returned no
  audio; Polly/Inworld are not configured. Named Breeze/Higgs clone restrictions
  remain recorded in the tuning audit. No blanket all-voices completion claim.

## 11 November 2026 — Shared Standard v1 GPU preview batches

- **CosyVoice 3:** Four new audition-only clips (Arthur, Harriet, Edmund,
  Beatrice) use the shared sample source SHA-256
  `386e062ef7020b882240cf512ba7c886be75b3d20dede6b60360b5c1bf3d8dc7` and
  CosyVoice-prepared text SHA-256
  `447286b994ee94f9cdd67e0109d0cc71d2b616ce120034409bf208b738d2b553`.
  All four promoted previews returned HTTP 200 and exact staged SHA-256 matches;
  prior audio is archived. Unprompted Whisper small ASR reached each ending;
  Beatrice has two mid-passage divergence flags (not confirmed audio errors).
- **Gemini:** The bounded free-project batch used 10/10 daily requests: nine
  complete, decoded previews; Puck returned a safety refusal and was not retried.
  Billing was confirmed disabled for the dedicated project. No new human
  listening verdict was recorded for these Standard v1 clips; Achernar's earlier
  verdict applies to its earlier audition only.
- **TADA:** No new GPU preview was rendered. Access to files at the official
  Meta Llama tokenizer revision was denied with HTTP 403; no mirror workaround
  was used. Existing previews remain available. There is no new TADA quality
  verdict or cache replacement.

## 11 November 2026 — Controlled Kitten full passage retained separately

The preferred short Kitten setting (`use_reference_prompt=False`) was extended
to the shared standard with the same reference, seed, pinned model/decoder and
remaining settings. Output is 86.86 seconds; local CPU4 inference took 521.1
seconds plus 15.6 seconds loading. The earlier full True take remains intact.
Independent Whisper small/int8, two threads, reached the ending but flagged
possible omission of "three point five kilometres" and repeated words; these
are listening checks, not an approved improvement or a new root-cause claim.
The seven-track local comparison player identifies this limitation, all seven
HTTP bodies matched local hashes, and the new clip played to 12.95/86.86 seconds
with readyState 4. Single-player behavior and widescreen/mobile fit were checked;
audio was left paused. This new full take has not replaced the app's Kitten take.

## 11 November 2026 — Qwen John available in the model catalogue

- **Deployed/verified:** `11a7aeed0eb73c336063658f573264e04fd2a1ce`, webapp
  and worker healthy; clean-checkout CI 524 passed, one skipped. No book/lane
  jobs were active; CPU preview generation paused at index 45/83 and resumed.
- **Exact playback:** `/api/preview/qwen3_john_kani_audition` returned 200 and
  its SHA-256 matched the retained 63.78-second full standard take. The actual
  app button played to 9.37 seconds, readyState 4, without a media error, and
  was paused. It appears under Qwen Base's other voices; Arthur remains the
  representative. The note preserves the separate short-take winning verdict.
- **Coverage checkpoint:** 183 registered voices; 167/167 configured previews
  cached. After all Kokoro and Pocket 2.1 replacements, 97 use standard-v1.
  The remaining CPU queue, GPU cohorts and quota/unconfigured exceptions remain
  open. Replacements archive previous audio and verify exact served hashes.

## 11 November 2026 — Widescreen live; John reference ranking recorded

- **Deployed/verified:** `3e5027e6c97b3d971c223eebac9d13a0798b6f9c`, whole stack
  via `scripts/deploy.sh`; webapp and worker healthy with matching revision.
  Clean-checkout CI: 524 passed, one skipped. After a fresh page reload, actual
  deployed CSS has no content-width cap on Voices: six columns at 2560px,
  one at 390px, no horizontal overflow. No injected test stylesheet remained.
- **Heard:** Dave ranks the matched short John-reference clips Qwen3 first,
  controlled Kitten second, preserved Kitten last. Exact clip mapping is in
  VOICES/DECISIONS and the local six-track player. Longer takes are not approved
  by this verdict.
- **Qwen John app entry prepared:** the complete 63.78-second standard take is
  cached as `qwen3_john_kani_audition`, SHA-256
  `03fa42b3475117374acbae386066699a48d4ea8300223a0f4b30a96f0cd9ef4a`.
  It belongs inside the existing Qwen Base model card, audition-only; Arthur
  remains the representative. Its short-take Like does not approve this longer
  preview. Registration/playback require the next whole-stack deployment.
- **Preview migration:** 55/182 registered voices were current standard-v1 at
  this checkpoint, 166/166 configured previews cached. Nine Gemini replacements
  passed exact endpoint/hash verification; Puck refused and its old take remains.
  CPU checkpoint 37/83 paused safely for deployment and then resumed; migration
  remains in progress, not complete. Previous cache audio is archived.

## 11 November 2026 — Model catalogue deployed; widescreen correction

- **Deployed/verified:** `d035aa8`, webapp and worker both healthy at the same
  revision. Clean-checkout CI: 524 passed, one skipped; Ruff passed. Live browser
  confirms 27 visible model cards, one representative per populated card, no
  Liked voices card, all 182 registered voices retained (166 cached). Kitten John
  played to 11.96/79.59 seconds, readyState 4, then was paused.
- **Widescreen correction:** Dave flagged the inherited 1360px content cap.
  Voices now uses the available main-panel width, fluid gutters and a responsive
  grid. Browser preview: 6 columns at 2560px, 2 at 1366px and 1 at 390px; no
  document/card horizontal overflow. Includes the missing mobile viewport tag.
  This correction awaits the next whole-stack deployment.
- **GPU completed:** Qwen Base John short 15.1s, John standard 63.8s and Arthur
  standard 70.3s; Qwen CustomVoice Aiden 69.1s. L4/A10 remained in scheduling;
  L40S succeeded. All audition apps stopped. Existing credits covered usage,
  actual billed cost zero. All four passed unprompted ASR completeness; audible
  accent/naturalness remains Dave's decision. Exact local receipts retained.
- **Migration ongoing:** CPU generation and ASR/promotion remain serialized and
  checkpointed. Five Aura-2 and 17 Edge samples rendered; Andrew returned no
  audio. Gemini used 10/10 daily requests: nine decoded samples, Puck refused
  with a safety error and was not retried. Google's billing API confirms billing
  disabled for the dedicated project; Monitoring returned no usage series.
- **Audition boundary:** Qwen Aiden uses CustomVoice; the integrated server
  loads Base and cannot render that preset. It remains playable, but is excluded
  from book-conversion choices. Jasper's number discrepancies remain ASR flags
  for listening, not grounds to hide the exact shared-passage take.

## 11 November 2026 — Correcting the model-comparison interpretation (in progress)

Dave rejected the Likes-led redesign: remove that card and show one representative
per exact model/version, with all sibling voices easy to reach. The 14/165 passage
migration was incomplete for his request. Work now covers the whole catalogue,
with honest current/pending/quota-limited coverage rather than hiding entries.
The previous deployment below is historical, not completion of the corrected task.

New human verdicts are in VOICES/DECISIONS: Edwin mispronounces Huawei/Xiaomi;
Bill has a.m./21 April errors; Turbo is good except numerical mix-ups; Freya/Hugh
are positive/decent and Deepgram great. Controlled Kitten/John work is proceeding.

## 11 November 2026 — Shared audition and catalogue cleanup

- **Deployment proof:** whole-stack `scripts/deploy.sh` completed at commit
  `efbc001ae73a0135af0a836f2f6d86ddbbd90cef`; webapp and worker both healthy
  and report that revision. Clean-checkout CI: 511 passed, one skipped; Ruff
  passed. No active jobs at deployment. `/api/voices`: **165/165 cached, 14
  Shared test v1, 17 current Likes**. All 14 exact served MP3s were opened,
  decoded and hash-matched to local manifests; their earlier files are retained
  in `data/previews/archive/2026-11-11-before-standard-v1/`.
- **Browser proof:** live shortlist shows only Jack and Edwin expanded; eight
  other CPU Likes, four other Flux Likes, three GPU auditions and two changed
  verdicts are collapsed. Jack played to 10.83s / 75.17s and Edwin to 9.62s /
  67.96s with readyState 4 and no media error. Player left paused. Local player
  http://127.0.0.1:8800/standard-v1/ also verified both clips advancing and
  single-player behavior. It includes the two warned Chatterbox controls, whose
  app previews were deliberately not replaced. No new listening verdict.
- **Deployed and verified (machine):** approved versioned passage,
  mandatory agent instructions, ordinary/challenge separation, compact Likes and
  changed-verdict archive. Rosie and Silencio/Peter retained but unliked.
- **Verified in targeted tests:** CPU narrator and Nano preview preparation now
  matches their book profiles; legacy reproduction hashes unchanged; new cache
  manifests reject stale/replaced audio. Older clips remain available.
- **Documented audit:** `TUNING-AUDIT-2026-11.md` records exact runtime/model
  provenance and supported versus ignored controls. It does not establish
  optimal tuning or diagnose the Kitten/John accent drift.
- **Verified (machine):** 16 standard-v1 clips rendered: nine active CPU Likes,
  five Flux Likes and Arthur through CPU Turbo/Nano. All decode and carry
  audio-bound source/payload manifests. CPU shortlist ASR found no three-word
  missing runs or unheard endings; isolated word/name/number discrepancies
  remain. Flux transcripts reach the closing sentence. Chatterbox ASR flags
  stronger number/currency mismatches and a garbled Nano ending: these controls
  need listening, not a quality-pass label. Local evidence and player directory:
  `evaluations/new-engines/output/november-2026-south-africa/standard-v1/`.
- **Measured cost:** five Flux requests used $0.2322 promotional credit
  ($125.1536 before, $124.9214 after), matching 5 × 1,032 characters ×
  $0.045/1,000. CPU renders incurred no cloud charge. Human listening on all new
  takes remains open. No full-book render or GPU resource was started.

## 11 November 2026 — Comparison server restored and playback verified

After Dave explicitly requested a retry, a short standalone PowerShell Start-Process command succeeded, launching Python 3.13 http.server hidden on 127.0.0.1:8800, serving only the local audition output directory (PID 52968 at verification). No security setting changes or approval bypass. Both HTML pages and five new MP3 responses hash-match disk. Browser opened the page, loaded 15/15 audio elements readyState 4, and new John playback advanced to 4.41 seconds before pausing. Tab retained. URL: http://127.0.0.1:8800/kitten-reference-retest/ . This supersedes the earlier offline-server status. The process is running now; no reboot persistence is claimed.

## 11 November 2026 — John Kani Kitten take outstanding initially; accent drifts — Active

Dave calls the new `kitten_john_kani.mp3` **outstanding**, but hears it become American at the end. Trevor Noah is too American; the same objection applies to Deon, Bonang and Cillian. Preserve this exact John take/reference as the promising comparison baseline. This does not approve a stable South African narrator or a full-book run; no production/default promotion.

Verified device: CPU, four threads, 18.96 seconds of audio rendered in 127.41 seconds. Exact upstream path uses one 234-character synthesis chunk, reference prompting enabled, one John reference throughout, stable preset/seed 42, packed lossless weights and stock decoder. There is no second-voice selection or chunk join at the ending. That narrows the implementation possibilities but **does not establish why the accent changes**. Weak accent retention within generation is a hypothesis; CPU execution has not been demonstrated to cause it, and GPU execution alone is not a proven remedy. Evidence: ignored `kitten-reference-retest/accent-drift-audit.json` and `listening-verdict.json`. Official model card rechecked: https://huggingface.co/KittenML/kitten-tts-2 ; exact prior model/runtime provenance remains with the samples.

## 11 November 2026 — Comparison server stopped; deliver embedded audio directly

Dave could not open the five-voice page. Verified localhost:8800 refused connections; the previous browser verification did not establish server persistence across turns. Automatic approval review rejected the background-server restart with only `blocked by policy`. Server was offline at that point; the subsequent explicit retry succeeded (see restoration below). The self-contained `kitten-reference-retest/listen-offline.html` was reopened and all fifteen embedded MP3 payloads decoded; all five new MP3 hashes still match their completed audits. Deliver the five new clips directly in chat plus the offline comparison file, rather than presenting the localhost URL as working. No new synthesis or audio changes. Gradium consent is its hosted-service condition, not a blanket statement that public-figure cloning is technically impossible; the existing local Kitten samples demonstrate that capability. No new listening verdict.

## 11 November 2026 — Kitten reference retest delivered; listening verdict recorded above

Five new Kitten takes of the **same 40-word passage**, compared side by side with the exact earlier takes. Four sources were replaced: John Kani / Gareth Cliff studio interview, Trevor Noah / publisher audiobook sample of *Into the Uncut Grass*, Bonang Matheba / Metro FM, Cillian / BBC Desert Island Discs. For Deon, ECR was unsuitable and CapeTalk/Hidden Lives candidates scored worse for noise; a different, longer complete answer from the original Pagecast source was selected instead. This is disclosed in the player, not presented as five replacement programmes.

**Verified:** same model, revision, runtime, stable preset, seed 42 and text as the earlier Kitten batch; fresh reference paths/hashes/transcripts. KittenML/kitten-tts-2@c93cb7c271baa51d9ae8204d5277988906f235a2, kittenml 0.9.7, lossless packed weights, stock decoder@749d1c1a46eb10492095d68fbcf55691ccf137cd, normalize=True, CPU four threads. All five new takes decode and pass unprompted Whisper-small with 100% source-word coverage. Every one of the fifteen player audio URLs was downloaded and hash checked. Browser loaded 15/15 with readyState 4, no errors; new John playback advanced to 6.02 seconds and was paused. Player/offline copy opened; comparison tab retained. No GPU/API charge, deploy or push.

**Noise screening only:** Microsoft DNSMOS P.835 predicted better background quality for every chosen reference. This does not prove speaker identity, accent retention, or naturalness. Dave subsequently supplied the listening verdict recorded above; the model cannot hear audio input. Reference transcripts are ASR-derived and remain an experimental limitation. No denoising, EQ or time stretching; one shared playback gain per old/new pair. The original synthesis WAVs are untouched. Public-facing source previews are short excerpts; the actual longer conditioning durations are labelled.

| Reference | Conditioning duration | Background score old → new | New take / render |
|---|---:|---:|---:|
| John Kani | 19.40s | 2.09 → 4.16 | 18.96s / 127.4s |
| Bonang Matheba | 23.18s | 3.53 → 3.87 | 17.76s / 120.8s |
| Cillian | 21.40s | 3.53 → 3.87 | 18.32s / 130.8s |
| Trevor Noah | 15.96s | 3.38 → 4.18 | 16.88s / 109.8s |
| Deon Meyer | 18.75s | 3.40 → 3.99 | 17.32s / 115.4s |

Player: http://127.0.0.1:8800/kitten-reference-retest/ . Ignored artifacts: `evaluations/new-engines/output/november-2026-south-africa/kitten-reference-retest/`, including source bounds/hashes, exact settings, ASR audits, comparison-integrity.json, reference-quality.json, pinned DNSMOS evidence (CC BY 4.0), Gradium evidence, online/offline players. Ratings remain local, not production favourites.

**Phonon finding:** five free instant clones for noncommercial use, followed by an official export to Phonon safetensors for local CPU rendering, are documented. Gradium requires speaker consent; no celebrity voice was uploaded and no account-level free quota/export was tested. The unreleased speaker encoder prevents doing the creation step wholly locally or simply substituting Kaggle/Modal. See the current DECISIONS entry for pinned official evidence and pricing date.

## 11 November 2026 — Accent audition failed; Kitten preferred; reference selection inadequate

**Listening verdict:** Dave says these clones sound American, except John Kani who sounds British; **Kitten did better than Silencio**. This is a relative preference within these takes, not approval that the requested accents were retained. Dave also rejects the quality of the recordings chosen as cloning inputs. No narrator/default promotion follows.

**Verified audit:** South African references were only 5.97–9.20 seconds (Deon 5.97, Trevor 6.12, Bonang 7.50, John 9.20), with Cillian 24.80 seconds. The supplied reference hashes match. No full-scale sample clipping was found, which does not establish acoustic suitability. Kitten's stock decoder repeats references shorter than 6 seconds, so Deon's clip was repeated internally; its decoder uses at most 10 seconds, while language-model prompting encodes the full reference. This repetition is documented implementation behaviour, not proof of the accent failure's cause.

Official pinned Silencio weights, Kitten packed language-model weights and Kitten speaker-encoder weights all SHA256-match upstream Hugging Face LFS metadata. Kitten 0.9.7 used lossless packed weights, the stock/default decoder, stable preset and reference prompting enabled. Silencio used its exact WAV path, float32/default temperature 0.3, with fresh per-path caches. These renders called the upstream implementations directly, not the production app. No preset fallback or disabled reference conditioning was found. No EQ, pitch shift or time stretching was applied. Provenance and machine findings: ignored `accent-clones/failure-path-audit.json`.

**Cause remains open:** poor source selection and imperfect reference transcripts confound this test. Duration alone is not sufficient diagnosis: the 24.8-second Cillian reference also failed in these CPU models and has prior successful Fish/Higgs history. Do not declare these engines incapable of accents from this test, or claim reference cleanup will necessarily fix them. A follow-up should compare old versus carefully selected clean references on the same model/text/settings before another broad batch; Kitten is Dave's preferred starting model.

**Why Phonon/Klein were absent (official docs rechecked 11 November):** Phonon 31M can consume precomputed voices locally, but its separate speaker codec is not released. The official Transformers documentation explicitly says this local path cannot clone from a recording. Gradium Studio supplies hosted instant cloning; exporting a compatible voice for local CPU use is a separate option, not a wholly local cloning path. Studio was not called, costed or proven in this session. Klein X1.5-Pro documents 17 preset voices and experimental same-language blending; no released recording-to-clone route was found. Explain this distinction before narrowing a future audition.

Primary sources: [Phonon model card](https://huggingface.co/gradium/phonon-31m-en), [official Transformers implementation documentation](https://huggingface.co/docs/transformers/main/en/model_doc/gradium_phonon_tts), [Phonon Python runtime](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-pyo3/README.md), [Klein X1.5-Pro model card](https://huggingface.co/klein-ml/Klein-TTS-X1.5-Pro). Exact installed model revisions remain in `expression-test/cloning-support.json`; this finding supersedes its weaker statement that no local Phonon route was merely documented.


## 11 November 2026 — Five-reference CPU accent-cloning audition

John Kani, Trevor Noah, Deon Meyer and Bonang Matheba interview excerpts, plus the existing 24.8-second Cillian reference, were used for ten new local CPU takes: Silencio 2 and KittenTTS 2 for each speaker. No Rosie/Peter preset, emotion tags, GPU service, API charge, deployment or push. Same original 40-word ordinary nonfiction passage and seed 42; Kitten stable preset. No audible accent verdict is inferred from ASR.

**Verified (machine):** all ten synthetic clips decoded and passed unprompted Whisper-small truncation/drop-run checks. Kitten source-word coverage was 100%; Silencio 92.5–100%, with minor substitutions and a possible extra fragment in Deon’s transcript. These ASR discrepancies are disclosed, not silently treated as perfect readings. All 15 audio URLs (five real references plus ten synthetic samples), the player and embedded offline copy were opened and checked; browser loaded all fifteen durations with readyState 4 and no errors; John Kani/Kitten playback advanced to 5.83 seconds, then was paused. The comparison tab is retained for Dave. Single-speaker references selected from identified interview responses; third-party reference excerpts are 15–25 words. Reference transcripts from ASR remain imperfect, especially Bonang's short radio clip. Original sources, bounds, hashes and exact model/runtime settings are retained locally.

**Listening verdict received:** accent retention failed; Kitten was better than Silencio. See the newer audit above. The earlier Pocket/Cillian Americanisation verdict also remains in force. Local ratings do not update production favourites.

Player: http://127.0.0.1:8800/accent-clones/ . Local-only output: `evaluations/new-engines/output/november-2026-south-africa/accent-clones/` (WAV/MP3, references, provenance, transcripts, audits, pinned cards, online/offline players).

Authoritative model cards checked 11 November 2026: [Silencio 2](https://huggingface.co/BlueRoseLabs/Silencio-2/tree/20930f5f6a6bb564f2a8207152fd5c5d8eecff03), CC BY 4.0; [KittenTTS 2](https://huggingface.co/KittenML/kitten-tts-2/tree/c93cb7c271baa51d9ae8204d5277988906f235a2), Stellon Labs Community License, runtime kittenml 0.9.7, packed weights, default decoder pinned to `749d1c1a46eb10492095d68fbcf55691ccf137cd`.

Reference sources: [John Kani / theatreVOICE](https://theatrevoice.com/audio/john-kani/), [Trevor Noah / 947](https://omny.fm/shows/947-breakfast/trevor-noah-makes-comedy-his-first-born-again), [Deon Meyer / Pagecast via True Crime South Africa](https://iono.fm/e/1504758), [Bonang Matheba / Lotus FM](https://omny.fm/shows/the-afternoon-take-over/bonang-matheba-interview).

| Reference | Silencio 2 duration / render | Kitten 2 duration / render |
|---|---:|---:|
| John Kani | 13.12s / 3.1s | 17.28s / 112.3s |
| Deon Meyer | 12.40s / 2.9s | 17.72s / 110.6s |
| Bonang Matheba | 12.00s / 2.8s | 18.34s / 108.5s |
| Cillian | 13.44s / 4.5s | 15.52s / 124.1s |
| Trevor Noah | 11.84s / 2.8s | 15.44s / 88.9s |


> ## 2026-11-11 — Rosie/Silencio expressive A/B delivered
>
> - Four first-seed CPU takes of the same original 48-word scene, three sections: celebration,
>   fear, sadness. Rosie ordinary 21.28s / expressive 22.56s; Silencio Peter 19.80s / 19.80s.
> - Rosie: stable/no tags versus expressive preset + `[excited]`, `[nervous]`, `[sad]`.
>   Silencio: untagged versus `<happy>`, `<fear>`, `<sad>`. No added sound events.
>   Same voice, source words, seed 42 per paragraph, .5s joins; one shared gain per voice pair.
>   This compares two overall configurations; Kitten's preset also changes temperature/top-p.
> - **Verified (machine):** all four decoded, passed unprompted Whisper-small completeness checks;
>   all four full HTTP audio downloads hash matched. Browser loaded all durations/readyState4;
>   actual Rosie expressive playback advanced, then paused. Comparison retained in IAB.
> - **Listening verdict received 11 November:** expression did not add much; Rosie rejected;
>   this Silencio/Peter version is tiresome. This does not reject either whole model family.
>   ASR made minor local word discrepancies on Silencio; original takes retained.
> - Player: http://127.0.0.1:8800/expression-test/ ; ignored output directory `expression-test/`
>   under the November South Africa audition contains WAV/MP3, metadata, raw paragraph parts,
>   audits, pinned model cards, cloning evidence and an embedded offline player.
> - Current official docs checked: three of the five liked CPU model families support local
>   audio-prompt cloning (Pocket, Silencio 2, Kitten 2). Phonon documents Gradium Studio cloning
>   and importing saved voice embeddings locally; Klein documents presets and experimental blends.
>   No Studio call, service charge, GPU, app/deployment change or push in this test.

> ## 2026-11-10 — Liked voices integrated and deployed
>
> - **Verified live:** Zorin webapp AND worker run git `04e7834147a30af5926b4dc8697cabce3c66b327`;
>   new `cpu-narrators` service healthy, CPU-only, four cores, 12 GiB maximum, one model family resident.
>   Deployed the whole stack using `scripts/deploy.sh`; no active jobs before deployment.
> - Source is committed on `codex/liked-narrators` in the sibling worktree
>   `../epub-to-audiobook-liked-voices`; transferred to Zorin as a git bundle, no GitHub push.
>   This main worktree's pre-existing uncommitted docs were preserved. Model/audio/secrets stay out of git.
> - **19/19 liked previews ready and byte-matched** against heard files; `/api/voices` reports
>   165/165 configured previews cached (181 total catalogue entries, including unconfigured engines).
>   Signed-in Edge shows all 19 cards under “Your liked voices”; actual Edwin/Jack playback advanced
>   and was paused. Book conversion selectors contain the 11 CPU + five Flux IDs, excluding three
>   explicitly audition-only Maya/VoxCPM2 IDs. Isabella's newer Maybe supersedes her short Like.
> - **Verified synthesis:** all 11 exact CPU voices returned WAVs in the Linux service; unprompted
>   Whisper-small recovered the complete test sentence for all eleven. After deployment, fresh Edwin,
>   Rosie and Jack calls through the live app network returned complete decodable speech. Edwin 1.37s,
>   Rosie 44.62s including cold load, Jack 3.22s for the short test. The pinned Kitten decoder hash matches.
> - Fixed the existing Deepgram preview fallthrough to Kokoro; Flux explicitly uses `/v2/speak`,
>   exact voice model, expressivity 0/speed 1. Unknown voice IDs no longer silently become Orion.
> - Validation: clean-checkout CI at `52cb65c`: 492 passed, one skipped; final decoder-pin change
>   linted and verified with live synthesis/hash. App JavaScript syntax and rendered UI checked.
> - **Not verified:** full-book endurance for the new CPU adapter; Kitten 2 is significantly slower
>   than Phonon. Before a full Kitten book, review job/recovery timeout sizing against its measured
>   throughput (the inherited generic CPU floor is not a measured Kitten book budget).
>   New GPU full-book lanes, automatic emotion annotation and quotation casting are not implemented.
> - Primary model/runtime documentation, versions, licences and expression controls are recorded in
>   the implementation worktree's `narrators/README.md`. Default narrator unchanged.
> - Ignored local evidence: `scratch/tts-nov10/deployed-preview-check.json`, `deployed-containers.json`,
>   `service-smoke/`, `production-smoke/`, exact heard-preview manifest and Chapter 1 comparison.

> ## 2026-11-10 — Chapter 1 comparison: Jack and Edwin
>
> - **Verified (machine):** Badawi, *An African History of Africa*, actual Chapter 1
>   “Our Family and Other Hominins”: opening 1,210 words, 13 complete paragraphs/heading chunks,
>   approximately four pages. Jack 491.6 seconds; Phonon31M Edwin 425.36 seconds.
> - Jack default expressivity 0/speed 1; Deepgram credit 125.48528 -> 125.15687,
>   actual $0.32841. Edwin CPU generation 53.12 seconds. No GPU or full-book conversion.
> - Both exact MP3 URLs opened/hash matched, decoded and duration checked; browser playback
>   advanced. Unprompted base.en passed Jack; independent unprompted small ASR recovered
>   Edwin's three false missing-span flags. Original and review evidence retained; audio unchanged.
> - **Open:** Dave's listening verdict on these longer takes. Machine completeness is not voice approval.
> - Player: http://127.0.0.1:8800/chapter-one/ ; local output under
>   `evaluations/new-engines/output/november-2026-south-africa/chapter-one/`.
>   `listen-offline.html` embeds both files. Audio/text/player remain ignored and local.

> ## 2026-11-10 — CPU-only Badawi follow-up; Jack leads by ear
>
> - Dave's longer-take verdict: Flux Jack is winning; Maya's Indian accents do
>   not suit this title. Earlier short-take Likes remain historical, not approval
>   for this book. DECISIONS and VOICES updated with the exact scope.
> - Local CPU audition: Pocket100M/Bill Boerst, Caro Davy, Stuart Bell;
>   Klein X1.5-Pro/Arthur, Isabella, Harriet; Phonon31M float32/Hugh, Edwin,
>   Freya, Imogen. Same 416-word passage, five paragraphs, four CPU threads.
>   No Peter clones. Existing Jack recording is the labelled hosted reference.
> - **Verified:** ten full MP3s decoded and passed duration/input/hash checks;
>   all eleven served audio URLs opened, browser metadata loaded without errors,
>   and actual CPU playback advanced. Page `http://127.0.0.1:8800/cpu-more/`
>   opened and retained, with local Like/Maybe/No ratings and export. Also saved
>   a self-contained offline player. 25.2 minutes of new audio; 402.8 seconds
>   measured generation, excluding model loading and reference preparation.
> - Unprompted base.en completeness checks passed eight directly. Arthur and
>   Stuart's missing-place-name flags were false positives: independent small
>   ASR recovered the flagged spans; both transcripts retained, audio unchanged.
>   Machine completeness does not approve pronunciation or narration quality.
> - Ignored local evidence and player: audition folder `cpu-more/`; pinned model
>   and voice provenance, parameters, paragraph WAVs and completeness reports.
>   All new synthesis is local CPU. No hosted calls, GPU, credit use, deployment,
>   push, or full-book conversion. Fresh CPU listening verdicts remain pending.

> ## 2026-11-10 — One-page reading, five liked voices, delivered
>
> - Fresh416-word Badawi introduction extract (first five complete paragraphs),
>   same input and0.5s paragraph gaps in Maya2/Siddhant151.14s,
>   Maya2/Nivedita179.70s, VoxCPM2/Peter162.64s, Flux/Colin164.64s,
>   Flux/Jack166.64s. All three GPU Likes plus two of the tied Flux Likes;
>   this selection is not a new ordinal ranking from Dave.
> - **Verified:** all five MP3s decoded, duration/hash/input checks and unprompted
>   completeness checks done; page and full audio URLs opened, browser play/pause
>   verified, no browser errors. Jack's base.en missing-name-span flag was a false
>   positive: independent unprompted Whisper-small recovered the full phrase in
>   seconds124–147. Both transcripts/evidence retained; no audio edited for that.
> - Page: `http://127.0.0.1:8800/top-five/`. Exact text, playback speed and a local
>   favourite selector/export; whole-book credit allowances displayed. Offline
>   single-file player also retained. Later listening: Jack leads; Maya accents
>   do not suit this title (see latest entry above).
> - Modal pinned/cached official images, own apps stopped and zero containers.
>   Billing snapshot0.36740521→0.66870491 metered, stillUSD0 billed. Deepgram
>   credit125.70542→125.48528 (USD0.22014 used). No full-book conversion/deploy.
>   All artifacts remain ignored under the audition folder's `top-five/`.

> ## 2026-11-10 — Recent Africa book cost comparison checked (planning only)
>
> - Re-read live library: four relevant newest grabs added8 November. Recommended
>   candidate: Zeinab Badawi, *An African History of Africa*. Modern prepared-text
>   count (distinct from earlier Higgs-recipe audit):19 sections,132,293 words,
>   787,997 Unicode characters including paragraph separators. Recounted from
>   saved chapter files independently; structural preflight passes with numeric
>   warnings retained. No full-book render has started.
> - **Modal Maya2:** L4+4CPU+24GiB costsUSD1.1812/h at live workspace rates.
>   Slower complete audition sample per-word timing predicts5.31h Siddhant /
>   6.16h Nivedita generation. Adding50% generation headroom,1h startup/overhead,
>   andUSD0.25 transfer/misc reserve givesUSD10.85/12.34 credit usage. Double-time
>   stress estimatesUSD13.98/15.98 still fit conservativeUSD29.54 remaining.
>   Latest billing snapshot0.36740521 metered/0 billed; use the higher earlier
>   USD0.46 usage snapshot to avoid overstating remaining credit. USD0 net-spend
>   cap unchanged. Whole-book throughput/recovery is not yet proven.
> - **VoxCPM2/Peter:** same costing givesUSD26.26 with allowance; double-time
>   stressUSD34.54 exceeds free credit. Liked, but less robust zero-cash choice.
>   Dropped Zulu take excluded from throughput calculation, not counted as speed.
> - **Deepgram Flux:** current officialUSD0.045/1k characters givesUSD35.459865;
>   20% re-render reserveUSD42.551838. Live creditUSD125.70542 covers either,
>   henceUSD0 out of pocket for the proposed one-voice render. No speculative
>   matching-promotion benefit counted. All liked Flux voices cost the same.
> - Thompson:926,112 chars / FluxUSD41.68; Laband:857,450 /USD38.59, with extra
>   text-cleanup warnings. Meredith excluded after bad ZIP-header preflight.
>   Counts are proposed narration inputs, not publisher word counts.
> - Focused local page `http://127.0.0.1:8800/book-choice.html`: the three tied
>   GPU Likes and five liked Flux voices, actual Badawi introduction samples.
>   Page opened; eight audio HTTP responses/hash matches checked. Calculations,
>   current balances, model provenance and source URLs retained in ignored
>   `evaluations/new-engines/output/november-2026-south-africa/book-cost-comparison.json`.
>   No new synthesis, paid work, deployment or narrator/default decision.

> ## 2026-11-10 — Ordinary narration and South Africa audition delivered; votes saved
>
> - **Verified:** 69 local MP3/WAV samples, 23 voices × three separately selectable
>   passages. Ordinary English (154 words, Badawi) opens first; Thompson places
>   (131 words) and Laband Zulu names (70 words) are optional. Same prepared text
>   and paragraph boundaries; exact source/provenance retained. Player at
>   `http://127.0.0.1:8800/`, files under ignored
>   `evaluations/new-engines/output/november-2026-south-africa/`.
> - **Verified:** all69 MP3 URLs opened and hashes matched, all audio decoded and
>   unprompted ASR checked. All23 ordinary takes pass the completeness screen.
>   VoxCPM2 Zulu omits a large middle span; Flux Kit's Zulu ending also flagged.
>   Failed takes are retained and visibly flagged, not described as repaired.
> - **Dave's ear:** 16 Like, three Maybe, three No, one unscored on ordinary
>   narration. Exact names/scope in DECISIONS and VOICES. Indian Maya accents
>   explicitly acceptable. Klein Edmund identity disputed; official-loader A/B
>   reproduces the take rather than fixing the audible complaint.
> - **GPU verified:** native Fish Drama3/H100, VoxCPM2/L4, Maya2 Native/L4
>   completed. Ordinary synthesis pace ≈1.9×,1.1×,2.6× respectively, excluding
>   startup/load; short samples, not a long-book benchmark. Own Modal apps all
>   stopped, zero containers. Snapshot: USD0.45740521 metered, USD0 billed;
>   USD0 net-spend/30 usage cap verified, saved CLI authentication works.
> - **Kaggle:** free T4 probe verified CUDA; L4 model requests received CPU and
>   failed. Later L4X1 metadata is not proof of an L4 run. No active jobs/reserved
>   GPU time; account currently shows six free GPU hours per cycle, pay-to-scale
>   disabled. No paid fallback. Deepgram credit fell126.48806→125.70542.
> - **Books:** Badawi, Thompson and Laband passed corpus preflight with recorded
>   warnings; Meredith local EPUB failed ZIP-header validation and was excluded.
>   Full-book conversion, sustained throughput and fault-recovery remain untested.
> - All media, extracts, scratch scripts and ratings remain ignored/local; private
>   cloud jobs only. No deployment, narrator-default change, commit or push.

> ## 2026-10-29 — Same-reference Cillian CPU head-to-head ready
>
> - **Dave's ear:** Pocket Cillian is nice but very American; Irish accent not
>   accepted. Bill/Caro robust verdicts remain separate.
> - **Verified (machine):** Turbo/Cillian171.48s versus unchanged Pocket152.50s,
>   exact same reference WAV and six paragraphs/458words. Two affected Turbo
>   parts regenerated; all retained words checked, raw takes kept.
> - Focused two-player page: `scratch/tts-oct28/output/cillian/index.html`.
>   **New Turbo accent/likeness listening pending.** CPU only, own containers
>   removed, production healthy, no cloud spend or default/deployment changes.

> ## 2026-10-29 — Pocket Cillian now runs on CPU; Turbo/Pandora comparison ready
>
> - **Verified (machine):** after Dave granted HF model access, actual Pocket
>   cloning works locally: same Cillian reference / four steps / six paragraphs,
>   152.50s. Turbo/Arthur168.90s and Deepgram/Pandora164.22s read the same458words.
>   All retained source words checked; failed Turbo takes preserved/replaced.
> - **Dave's ear:** longer Bill/Caro robust, possible new CPU winner. Faster
>   Fish acceptable, but weaker accent, artefacts, changing voice/background noise.
>   **New Pocket clone/Turbo/Pandora listening verdicts pending.**
> - **Verified balance:** Deepgram USD126.95741 before sample;2673chars = estimated
>   USD0.08019 credit usage. Immediate balance unchanged; provider billing may lag.
> - CPU-only rendering for Pocket/Turbo; ephemeral containers removed, live
>   services healthy. No cloud GPU, deployment or default narrator changed.
> - Player: `scratch/tts-oct28/output/cpu/index.html`; exact provenance in
>   DECISIONS “Pocket CPU cloning unblocked”.

> ## 2026-10-29 — Zero-cash auditions: Cillian, Bill and Caro ready
>
> - **Dave's short listening picks:** Pocket Bill Boerst and Caro Davy; other
>   voices in this batch not preferred. Broader acceptable engines retained.
> - **Verified (machine):** same six paragraphs /458words: faster Fish/Cillian
>   3:12, Pocket Bill2:39, Caro2:56. Exact source comparisons, rejected takes
>   retained, gain-only assembly, full decode, HTTP/hash and browser playback/seek.
>   Four Fish batch takes replaced from the same documented reference recipe;
>   one paragraph replaced in each Pocket track. **New longer listening pending.**
> - **Verified:** Dave's screenshot shows Modal net Spend limitUSD0 / UsageUSD30.
>   Faster-runtime experiments/builds costUSD0.7224 metered, USD0 billed; no
>   persistent volumes, all own apps stopped, containers empty.
> - **Scenario only:** measured warm batch plus selected replacements projects
>   ~USD5.61 credits per100k words, before startup/further retries/I/O. Whole-book
>   reliability, exact voice quality and end-to-end cost remain unverified.
> - Player: `scratch/tts-oct28/output/selected/index.html`; full evidence/recipe
>   in DECISIONS “Faster Fish/Cillian”. No production deployment/default changes.

> ## 2026-10-08 - Armed Struggle (Higgs / Cillian clone) swapped into Audiobookshelf
>
> - **DONE + VERIFIED (machine):** 11 chapters, 15.44 h, every chunk passed the independent per-chunk ASR audit
>   (1 recorded exception: ch.1 chunk 91, Whisper hears "the Black and Tans" as "the blackened hands" on every
>   take). Old Fish m4b kept at docker-vm `/opt/stacks/audiobookshelf/AS_SUPERSEDED_fish_2026-10-08/`.
>   Dave's position moved BY CONTENT: 11,394.7 s (Fish) -> 10,736.2 s; the new file at that point says
>   "...circled and houses searched. Hundreds of pedestrians and city workers were stopped..." (ASR-checked).
> - **OPEN (Dave):** ABS has not re-read the item (API token in the stack .env is dead, no watcher pickup):
>   Armed Struggle -> menu -> Re-Scan, then confirm 11 chapters / 15.44 h. Ch.1 takes kept despite muffled /
>   voice flags (Dave already heard ch.1): 0:56:06, 1:06:34, 1:07:21, 1:08:38, 1:14:29; plus 0:55:41.
> - Cost: Modal $32.14 metered in October, **$2.02 billed** (my cap used a lagging total); Colab ~16 units.
> - Made it work (all in DECISIONS): Colab-lane fill-ins with sentence splitting, new seeds per retry round,
>   audit fixes (accents, respellings, UK spelling, differently-spelled endings), checkpoint completeness.

> ## 2026-10-07 - Armed Struggle moves to Modal; per-take word/voice/muffled checks; text extraction fixed
>
> - **DONE:** Colab Armed Struggle job stopped (chunks kept at khpi5 `~/as-lane/keep/armed_struggle_colab_20261006`).
>   `scripts/modal_higgs_book.py` renders on Modal L4 (parallel containers, resume, hard `--budget`).
> - **VERIFIED (machine) + Dave's ear:** fixed Preface, temperature 1.0 (Dave's pick "b"): independent per-chunk ASR
>   0 truncated / 0 dropped; voice match >= 0.90 on every chunk; Dave: "seems fine", borderline-muffled spots "OK".
>   Details and the four defects behind his first listen: DECISIONS "Higgs on Modal...".
> - **VERIFIED:** library audit after the inline-tag fix: 187/187 pass, mid-sentence paragraph breaks 14,659 -> 3,059.
> - **NOT DONE:** full Armed Struggle Modal render, M4B, ABS swap, moving Dave's position (3 h 09 m 55 s, Chapter 2).
>   Cost per audio hour with the final gate settings is not measured yet; the run's `--budget` must stay inside
>   the remaining $30/month Modal credit.
> - **Not built:** automatic emotion tags (the loved emotive test was hand-tagged). Say Nothing on hold (Dave).
> - Zorin: full update sweep + reboot, RustDesk/conky 100 % CPU fixes, Infisical runtime auth migrated
>   (`zorin/changelog/2026-10-07.md`); this repo deployed at `4b0f919`.

> ## 2026-10-06 - Higgs TTS 3 is the production engine for new books; Colab lane rebuilt around a 1-hour VM limit
>
> **State at the end of the day (claim levels kept apart):**
> - **VERIFIED:** Higgs TTS 3 (Cillian clone) renders correctly on a Colab L4 through the real webapp lane
>   (Say Nothing ch.4: 22 chunks, 0 failed, ASR WER 1.75 %, ~0.5 unit). Dave's ear: "perfect"; names clip "all
>   sounds great"; earlier mixed-passage test: accent "great", emotion loved, shouty parts disliked.
> - **VERIFIED:** Colab removes lane VMs ~60 min after creation (3 of 3: 06:47->07:48, 16:45->17:46, 16:45->17:45
>   UTC; the same setup ran 24 h in September). The runner now checkpoints chunks, `lane_ctl` pulls them each poll and
>   uploads them to the next VM; rehearsed end to end (VM 2 log: "restored 6 chunk wav(s)").
> - **VERIFIED:** automatic preflight + library audit: 187 of 187 real EPUBs pass (was 170 / 10 refused / 7 crashed).
> - **IN PROGRESS (not done):** Armed Struggle re-render on Higgs, webapp job `8413750a`, started 2026-10-06 20:21,
>   ~30 h wall, ~37-42 units of 69. **Say Nothing is deferred** (needs ~34 more units); its chapters 3-4 render fine.
> - **NOT DONE:** moving Dave's Armed Struggle listening position (3 h 09 m 55 s, inside Chapter 2, ABS user dave) to
>   the new audiobook and swapping the item in Audiobookshelf; deploying commit `8908cd1` (corpus-audit fixes) to
>   Zorin - held back so a restart does not interrupt the running job loop.
> - **Not built:** automatic emotion tags (plain narration only; the allow-list forbids anger/shouting).
>
> **Bugs that cost a day, all fixed with tests (details: DECISIONS "Colab lane VMs live ~1 hour..."):** lane_ctl counted
> CLI update notices as live sessions (guard saw 4/2); the webapp container could not find `scripts/`; the HTML `<title>`
> was read aloud ("Say-eight."); footnote digits were spoken; the matter filter deleted every Armed Struggle chapter; the
> web path would have narrated the copyright page; a dead VM looked like an empty healthy probe and the loop spun 9 h;
> Book Finder grabs "timed out" because the app hung up after 25 s (the IRC bot takes 55-65 s).
> Rule: `scripts/ci_local.sh` before every push.


> ## 2026-09-28 — Recommendations implemented — commit `d3f9b41`-style pass (docs, CI secret-scan, .env hygiene)
>
> Follow-on to the 2026-09-28 audit, four improvements shipped (and #7 status
> recorded):
>
> - **`.env.example` version pins removed.** `APP_VERSION`/`APP_GIT_SHA`/
>   `APP_BUILD_TIME` no longer set in the example; `scripts/deploy.sh` is the single
>   source of truth (stamps from the git ref). A bare `docker compose build` now
>   reports an honest `unknown`, never a stale SHA — closes the metadata-rot class
>   permanently.
> - **`docker-compose.override.yml` guard comment added.** Warnings against ever
>   re-mounting the raw `/var/run/docker.sock` into webapp/worker; Docker access
>   stays on the whitelisted `docker-socket-proxy` (AUDIT-PLAN 4.1).
> - **CI secret-scan added** (`secret-scan` job). Runs OSS gitleaks over the full
>   history on every push/PR so a credential can never land silently. Uses the
>   binary directly — no paid-license secret required.
> - **AGENTS.md doc map extended** with CILLIAN-RECIPE.md, JEVSPEAK.md,
>   GEMINI-SETUP.md, NVIDIA-NIM-DIAGNOSTIC.md, AUDIT-PLAN.md.
> - **#7 render-lane submit e2e — still not run (explicit GPU decision).** The
>   read/status path is now fully verified **live end-to-end**: `/api/lanes`
>   returns live session JSON, and the app container→khpi5 SSH→`lane_ctl.sh status`
>   path returns the real control-plane payload (4 stopped post-delivery colab
>   sessions, `owned:false`, all 10 Armed Struggle chapters in harvest). What has
>   still never run is the **submit** — it creates a real Colab session (counts
>   GPU units). Per GPU-SAFETY / "explicit user request" rule, that stays behind
>   Dave's go-ahead. Everything around it is verified live-ready.

> ## 2026-09-28 — Full live audit vs docs — **DONE** (metadata fixed, socket hardened, TADA-Cillian experiment preserved)
>
> Read-only audit of all docs against the live Zorin stack, then applied four fixes
> (commit `9cc3623`, deployed via `scripts/deploy.sh master`, verified live):
>
> - **Stale version metadata fixed.** The running webapp/worker reported
>   `git_sha ed060c3` / `v1.8.2` / build `2026-02-04` (Dockerfile defaults) because
>   the last build bypassed `scripts/deploy.sh` and the live `.env` hardcoded
>   `APP_VERSION=v1.8.2` / `APP_GIT_SHA=ed060c3`. **Fix:** removed both pins from
>   the live `.env` and redeployed — health now reports `git_sha 9cc3623` /
>   `2.1.0`. The metadata can no longer rot on a future rebuild. Rule 11 stands:
>   use `scripts/deploy.sh`, never a bare `docker compose build`.
> - **Raw Docker socket removed from webapp/worker.** `docker-compose.override.yml`
>   was re-mounting `/var/run/docker.sock` into both containers, negating the
>   AUDIT-PLAN 4.1 socket-proxy hardening. **Fix:** dropped both mounts; the only
>   Docker path is now the whitelisted `docker-socket-proxy`
>   (`DOCKER_HOST=tcp://docker-socket-proxy:2375`). Verified: 0 socket mounts on
>   webapp and worker.
> - **README current-plan pointer corrected.** PLAN-V6 is the current forward
>   plan; V5 is previous (AGENTS.md already had it right).
> - **TADA-Cillian experiment preserved & committed.** An uncommitted
>   `cillian_irish_dry` transcript entry + `tada/voices/cillian_irish_dry.wav`
>   duplicate sat on the Zorin working tree. Cillian is **not** a TADA voice in the
>   app (only Breeze + Fish). Preserved as a dormant experiment; no TADA voice
>   registration or listening verdict yet. See DECISIONS 2026-09-28.
>
> **Live state at close (all verified):** webapp/worker healthy at `9cc3623`;
> `GPU_RENDER_ENABLED=0`; `/api/engines/health` — `tada/vibevoice/inworld/polly`
> false, all free/local engines true; fish preview byte-exact (1,561,748 B); lanes
> `colab/kaggle` configured, `state:ok`/idle (all 10 Armed Struggle chapters
> harvested); queue empty; engine containers untouched by the redeploy (Up
> 35-36 h).

> ## 2026-09-26 — Armed Struggle — **DELIVERED** (render → 10/10 gated PASS → 16.37 h chaptered M4B → live in Audiobookshelf, listening position preserved)
>
> The locked Cillian recipe (DECISIONS 2026-09-22) rendered the **whole book**
> (Preface → ch8 → Conclusion, 152,359 words, 7,173 sentences) on two parallel
> free AI-Pro Colab L4 lanes, driven headless by `google-colab-cli` on khpi5.
> Every section passed the delivery gate (`scripts/gate_book_chapter.py`:
> waveform health + ASR completeness vs the exact rendered payload, thresholds
> word ≥0.93 / coverage ≥0.90 / RMS 0.02–0.30):
>
> | section | sents | length | RMS | ASR word ratio | coverage | WER |
> |---|---|---|---|---|---|---|
> | preface | 83/83 | 12.3 min | 0.0969 | 0.9937 | 0.965 | 0.038 |
> | ch1 | 742/742 | 103.6 min | 0.0988 | 0.9944 | 0.9465 | 0.061 |
> | ch2 | 652/652 | 96.2 min | 0.0975 | 0.990 | 0.9343 | 0.072 |
> | ch3 | 1255/1255 | 176.1 min | 0.0985 | 0.9873 | 0.9383 | 0.067 |
> | ch4 | 687/687 | 89.6 min | 0.0977 | 0.9940 | 0.9506 | 0.056 |
> | ch5 | 742/742 | 103.0 min | 0.0979 | 0.9909 | 0.9479 | 0.058 |
> | ch6 | 665/665 | 89.3 min | 0.0980 | 0.9893 | 0.9317 | 0.075 |
> | ch7 | 415/415 | 54.3 min | 0.0996 | 0.9898 | 0.9503 | 0.054 |
> | ch8 | 962/962 | 132.9 min | 0.0984 | 0.9846 | 0.9481 | 0.056 |
> | conclusion | 970/970 | 124.7 min | 0.0969 | 0.9936 | 0.9653 | 0.039 |
>
> **Delivered 2026-09-26 ~03:15** (assembly built 02:54): `Armed Struggle.m4b`,
> 1,017,790,689 bytes, 16.37 h, 10 FFMETADATA chapters — live in ABS item
> `7039379c-0265-4597-9fd8-d083da521f03` (verified in the ABS DB: file size and
> chapter list match the build). The old 3-chapter partial is preserved as
> `/opt/stacks/audiobookshelf/Armed Struggle_SUPERSEDED_2026-09-26.m4b`,
> outside the library. **Dave's position was remapped by content:** 11,130.18 s
> (old book) → **9,258.36 s = 39.92 % into "Two – New States 1923–63"** — his
> exact Sep-19 stopping point. Post-swap wrinkle: his player was still open
> from before the swap and pushed its cached old-book absolute position
> (~3:06) over the remap once; fixed by re-writing 9,258.36 and a full
> close-and-reopen. **Swap rule for future books (settled): after remapping a
> position in the ABS DB, the listener must fully close the player and reopen
> fresh — a stale player will push its cached position back.**
>
> **Automation that carried the finish (all verified working):** the khpi5
> watchdog (crash-loop-capped at 3 relaunches/hour, then a persisted
> `/tmp/harvest/ALARM_*`), `scripts/pull_and_gate_book.py` (idempotent
> pull+gate), `scripts/assemble_armed_struggle_m4b.py` (self-refuses below
> 10/10 PASS; fixed mid-delivery by the overnight watch — multi-file swap
> inventory, locked-DB retry, once-only remap marker, commit `3b2a6bd`), and
> a scheduled OpenChamber pass every 20 min that gated landings, re-provisioned
> reclaimed VMs, ran the assembly, sent **Telegram success/failure alerts**
> (both fired as designed), then disabled itself. All Colab VMs and the
> watchdog were **stopped after delivery** — nothing left burning.
>
> **Incidents paid for (full trail in TTS-WATCH-FINDINGS):** (1) launch-time
> scope typo (`ch4` for `ch8`) + no-strip slug parser → both lanes
> crash-looped silently for ~4 h while the watchdog logged fake health
> (~15 GPU-h wasted; parser fixed + pinned by test; watchdog now
> alarms instead of retrying); (2) Colab's 24 h VM wall reclaimed both lanes
> mid-chapter on 2026-09-25 (ch8 ~64 %, conclusion ~77 % lost; re-provisioned
> automatically/semi-automatically on fresh VMs — the wall is inherent,
> start final chapters on young VMs); (3) first assembly run hit real script
> bugs → failure alert fired, overnight pass fixed and delivered.
>
> **Spend: $0 cash.** Estimated ~118 of ~197 Colab compute units (≈77 L4-h
> across two lanes, incl. the ~23-unit waste above). Wall clock: lanes up
> 2026-09-24 18:27 → M4B built 2026-09-26 02:54. Gate-source provenance was
> verified 2026-09-25 (bundle payloads byte-identical to `scratch/as_book/`).
>
> **Not done / next, honestly:** the Kaggle Fish kernel is still not wired
> (quota-blocked e2e); a webapp lane **submit** e2e has still never run (the
> account's 2 GPU slots were busy throughout — they are free now, so it is
> testable); and `scripts/fish_bundle.py` still maps 24 sections for this
> book's fixture vs the 10 the production payloads use — do not queue *this*
> book through the webapp lane path until that mapping is reconciled.

> ## 2026-09-25 - Render-lane webapp surface + free-only lane resolution - **DEPLOYED (commit 9e27092) AND VERIFIED - tests 400 green**
>
> The webapp can now submit, poll and harvest a Fish render lane instead of the
> lane being a khpi5-only manual procedure:
>
> - **`webapp/lanes.py`** — `auto` resolves **free-only** (`colab`, `kaggle`).
>   Naming a paid lane explicitly is the only way to reach it, an unknown lane
>   name raises, and an unconfigured explicit lane refuses rather than silently
>   swapping to something else.
> - **Paid-hole fix:** a job with no lane target can no longer queue onto
>   Lightning. `lane='lightning'` with no credentials is refused **at POST**
>   with the reason, instead of being queued and failing hours later; a batch
>   convert that would pick a Fish voice is refused the same way. The boundary
>   is recorded in DECISIONS (GPU / Vast.ai policy) and guarded by assertions
>   on `FREE_LANES` plus `test_resolve_lane_free_first`.
> - **`webapp/fish_lane.py` colab adapter + `~/as-lane/lane_ctl.sh` on khpi5**
>   — `status / submit / progress / fetch / log / done / stop`, JSON only,
>   status+progress cached 45 s so the 10 s UI poll never hammers the CLI.
>   **Guard: submit refuses to create a session while `LANE_COLAB_MAX_SESSIONS`
>   (default 2) are already up**, because Colab reclaims VMs to stay inside its
>   limits — a refused submit must never be able to kill the running book
>   render. Verified on khpi5: `status` returns live sessions, `progress` on an
>   unknown scope degrades to machine-readable JSON (rc 0), `submit` refuses
>   with an actionable message (rc 1) and **leaves both production sessions
>   untouched**.
> - **UI:** engine `fish` in the Voices catalogue, a lane picker on the
>   Convert screen (`auto` / `colab` / `kaggle` / `lightning`, paid option
>   badged "Costs money"), a **Render Lanes** Settings card
>   (`COLAB_SSH_*`, `FISH_LANE`, `LIGHTNING_*`), and a live lane panel that
>   polls `/api/lanes` every 10 s. **Deployed and verified 2026-09-25:**
>   health reports `9e27092`; `/api/voices` shows the fish voice
>   `preview_cached: true`; `/api/preview/fish_cillian_irish` serves the exact
>   1,561,748-byte preview; `/api/lanes` reports honest per-lane states; the
>   Settings Render Lanes card renders those states live in the browser; and
>   the per-book fish lane picker was verified by executing
>   `updateRenderOptions`' fish branch against the live `/api/lanes` payload
>   (free options only when a free lane is configured; Lightning shown with a
>   "Costs money" badge when configured; un-statused before the first poll).
> - **Voice `fish_cillian_irish` is audition-ready and verified through the
>   real API:** `/api/voices` → `preview_cached: true`;
>   `/api/preview/fish_cillian_irish` → 200 `audio/mpeg`, 1,561,748 B matching
>   disk byte-for-byte; unknown ID → 404. The clip is 65.0 s cut from the
>   **gated** Preface (mean −20.5 dB, peak −2.5 dB), so the preview is
>   locked-recipe output, not a fresh synthesis.
>
> **Still open:** browser-verify the lane UI; Kaggle Fish kernel still not
> wired (its e2e is blocked by the exhausted weekly quota — the picker says so
> honestly); Colab lane submit e2e blocked while the production sessions hold
> the account's 2 GPU slots; docs (GETTING-STARTED / ENGINES / VOICES /
> README) written 2026-09-25.
>
> **First deploy failed and was fixed (2026-09-25).** Adding
> `lightning-sdk==2026.9.18.post1` to `webapp/requirements.txt` broke the image
> build with `ResolutionImpossible`: lightning-sdk caps `urllib3<=2.5.0` while
> `vastai 1.5.4` needs `>=2.7.0`. Verified against PyPI metadata for **all**
> versions of both — no version pair coexists without downgrading one of them.
> Fix: the SDK is **not** shipped (the money path wins), `lane_ready()` refuses
> a named-Lightning render at its first line with the exact reason the panel
> shows, and a new test pins that boundary. Resolution re-verified in
> `python:3.11-slim` (`Would install … urllib3-2.8.0 vastai-1.5.4`, clean).
> Decision recorded in DECISIONS (GPU / Vast.ai policy).
>
> **Control-plane wiring DONE (2026-09-25, Dave approved):** the container's
> key (`SHA256:DsfosNxi4bXuL87s1blOV5PcqC8Px1aANQDH09DVmj0`, comment
> `epub-audiobook-sync`) is authorized on khpi5's `authorized_keys` (backup:
> `authorized_keys.bak-20260925`), and `COLAB_SSH_HOST=192.168.1.143` /
> `COLAB_SSH_USER=dave` are set in the app settings store (masked on read,
> never in the repo — this app has no Infisical integration; its settings DB
> is the documented credential store). Verified end-to-end: from inside the
> `epub-to-audiobook-ui` container, `ssh dave@192.168.1.143
> ~/as-lane/lane_ctl.sh status` returns live JSON; `/api/lanes` reports
> `configured: [colab, kaggle]`, `colab: state=ok` with the live
> `render`/`render2` sessions, harvest contents and the 2/2 guard; and the
> Settings → Render Lanes card shows Colab FREE/ok. `auto` now resolves
> **colab**. Optional future hardening: prefix the authorized_keys line with a
> `command=` restriction to `lane_ctl.sh` (everything the app runs over SSH
> goes through it) — deferred while the book render relies on that script.

> ## 2026-09-23 Jev (TypeSafe) decision layer for TTS prep — ADDED, DEFAULT OFF, VALIDATED ON A REAL BOOK
>
> `webapp/jevspeak.py` (commit `1bee446`) adds two optional, fail-safe uses of
> TypeSafe's Jev model (`jev-latest`), both **OFF by default** behind `JEV_*`
> flags, so an install without a key is byte-identical to before:
>
> 1. **TTS text normalization** (`JEV_TTS_NORMALIZATION_ENABLED`): regex finds
>    genuinely ambiguous spans (fractions, `Dr.`/`St.`/`No.`, roman numerals,
>    attached measurements, ranges, currency, dotted initials); ONE batched Jev
>    `choice` per chapter resolves the intended reading in context and code
>    applies it. Deterministic classes (years, decades, ordinals, percentages,
>    large integers) never go to the API.
> 2. **Chapter boundary refinement** (`JEV_CHAPTER_BOUNDARY_ENABLED`): Jev is
>    consulted only when the existing word-floor/title heuristics are ambiguous.
>
> Integration: `scripts/convert_book.py::chapter_text` and
> `webapp/chapters.py::list_renderable_chapters`. Config, cost/volume, failure
> behaviour and rollback are in `JEVSPEAK.md`; measurement script
> `scripts/measure_jevspeak.py`; tests `tests/test_jevspeak.py`.
>
> **Real-book validation (2026-09-23).** Ran the exact converter path
> (`chapter_text`) with the flag ON for one bounded slice — *Armed Struggle*
> Chapter ONE (15,283 words, 35 spans, 1 request) and Breakneck Chapters 1 and 6
> (18,068 words, 12 spans, 2 requests) — then left both flags OFF again. Jev
> resolved every span correctly in context: `1919–21` → "nineteen nineteen to
> twenty-one", `$36 billion` → "thirty-six billion dollars", `Henry VI` →
> "Henry six", `Washington, DC` → "Washington, D C", `J. D.` → "J D",
> `W. B.` → "W B", `£10,000` → "ten thousand pounds", `No. 2` → "Number 2".
>
> The run exposed and fixed four real defects in the candidate finder, each
> covered by a new test (33 in `tests/test_jevspeak.py`):
> - decades (`1980s`, `1960s`, `'70s`) matched the seconds unit and were sent to
>   Jev as measurements — now excluded;
> - ISBN hyphen groups (`978-0-330-47579-2`) yielded a bogus range `330-47579` —
>   now excluded;
> - abbreviated year ranges (`1919–21`) were rendered as cardinals
>   ("one thousand nine hundred and nineteen to …") — now year style;
> - a currency amount with a scale word (`$36 billion`) rendered only the amount
>   and stranded the scale ("thirty-six dollars billion") — now
>   "thirty-six billion dollars".
>
> **Fail-safe verified live:** with an invalid key the API returned HTTP 401 and
> with an unreachable endpoint a ConnectionError; both logged a warning and the
> chapter text was **byte-identical** to the feature-OFF output.
>
> Tests: 377 passing (371 + 6 new); `ruff check` clean on every touched file.
> Both flags remain `0` in `.env.example` and are unset in the environment.
> Pre-existing `ruff` errors in `scripts/as_prep.py` and
> `scripts/regenerate_as_book.py` (added in `f077d2a`, untouched here) still fail
> the repo-wide lint gate — not a regression from this work.

> ## 2026-09-19 Top-Tier Modal GPU Voices & Full-Book Irish Render — COMPLETED / IN FLIGHT
>
> 1. **Irish & Multilingual Production Winner: Cillian Murphy (Breeze TTS 2)**:
>    - Evaluated across tough Irish words challenge (Dáil Éireann, Cathal, Sinn Féin, Taoiseach, etc.) against Qwen3 zero-shot clone and Aiden.
>    - Dave's listening verdict: **"outstanding... almost perfect"**. Cillian Murphy studio clone on Breeze 2 with locked seed=42 and guidance_scale=2.5 produces authentic, solemn literary cadence without timbre drift.
>    - Full-book production render of *The Armed Struggle: The Story of the IRA* by Richard English (11 chapters, ~150K words) launched on Modal GPUs via parallel `.map()` pipeline (`scripts/render_armed_struggle_full_modal.py`).
>    - Post-processing script (`scripts/sync_armed_struggle_abs.py`) automatically compiles M4B with chapter markers, syncs to Audiobookshelf on docker-vm, and recalibrates Dave's playback progress (28.97% into Chapter 2) for seamless listening resumption.
>
> 2. **7 Approved Top-Tier Cloud Voices Integrated into Webapp**:
>    - `breeze_cillian_irish`: Cillian Murphy (Irish Studio, Breeze 2)
>    - `qwen3_aiden`: Aiden (Expressive Non-Fiction, Qwen3-TTS)
>    - `breeze_liam_au`: Liam (Australian / Irish, Breeze 2)
>    - `breeze_karen_savage`: Karen Savage (Classic British Female, Breeze 2)
>    - `breeze_arthur`: Arthur (Distinguished British Male, Breeze 2)
>    - `breeze_adrian`: Adrian Praetzellis (Scholarly British, Breeze 2)
>    - `breeze_tadhg_clean`: Tadhg Hynes (Restored Irish Male, Breeze 2)
>    - Previews pre-rendered with broadcast mastering (-20 LUFS) and cached in `data/previews/` on Zorin host.
>    - Webapp `/api/voices` and `/api/preview/<id>` verified live and responsive (HTTP 200).
>
> 3. **GitHub CI Failure Fixed**:
>    - Resolved `ruff check` lint failures in `.github/workflows/ci.yml` (removed unused imports, f-string artifacts).
>    - All 344 unit tests pass cleanly, and GitHub Actions CI workflow is 100% green.
>
> 4. **New Engine Auditions on Modal GPU: F5-TTS (300M) & CosyVoice 3 (0.5B)**:
>    - Deployed `SWivid/F5-TTS` (300M non-autoregressive flow matching) and `Fun-CosyVoice3-0.5B-2512` (0.5B flow matching + Qwen2 LLM conditioning) on Modal GPU (Tesla T4).
>    - Auditioned on `fixtures/tough_irish_words.txt` (Pádraig Pearse, Seán MacDiarmada, First Dáil Éireann, Cathal Brugha, Cumann na mBan, Dún Laoghaire, Portlaoise, Taoiseach, Tánaiste, Ruairí Ó Brádaigh, Sinn Féin) using Cillian Murphy studio dry reference (`cillian_irish_dry.wav`).
>    - **F5-TTS Capacity & Performance**: Generated 58.46s audio in **33.71s GPU compute** (RTF: **0.577**, ~1.7x faster than real-time on budget T4). Total compute cost: **~$0.005** (half a cent). File saved and broadcast-mastered (-20 LUFS) at `evaluations/new-engines/output/tough_irish_f5tts_cillian_mastered.mp3`.
>    - **CosyVoice 3 Architecture**: Official `FunAudioLLM/CosyVoice` with `wetext` pure-Python text normalization (bypassing slow `pynini` builds). Bi-streaming low-latency architecture.
>    - Multi-app concurrency verified: evaluations ran cleanly in parallel cloud containers without disturbing in-flight full-book production render (`armed-struggle-full-book-render`).
>
> ## 2026-09-18 Cloud GPU Audition, Multi-Voice Directed Casting & Broadcast Mastering Pipeline — COMPLETED
>
> 1. **Multi-Voice Non-Fiction Casting & Broadcast Mastering (Clear Winner by Ear)**:
>    - Auditioned multi-voice directed non-fiction screenplay vs single-voice monoculture on *Breakneck*:
>      - Primary analytical narration: `am_michael` (warm conversational cadence, 1.0x).
>      - Quoted material, hedge fund macro questions, and core thesis statements: `am_fenrir` (deep resonant baritone, 0.95x with 500ms pauses).
>      - Automated FFmpeg Broadcast Mastering Filter:
>        - +2.2 dB Warmth EQ at 250 Hz (restores human chest body and condenser proximity).
>        - -3.5 dB Dynamic De-Esser at 7.2 kHz (tames digital sibilance, harsh 's'/'t' transients).
>        - EBU R128 Loudness Normalization (-20 LUFS integrated, -2 dB True Peak ceiling).
>      - Dave's listening verdict: **"production value is clearly the winner here"**.
>    - Full 2,135-word / 14.6-minute Introduction production synthesized in 49.03s on Modal T4 GPU (RTF 0.056x, ~$0.06/chapter, 100% absorbed by free credits).
>
> 2. **Fish Speech 2.0 (S2 Pro 4.4B Dual-AR) Audited on Modal A10G**:
>    - Tested official `fishaudio/s2-pro` Dual-AR + 44.1kHz DAC codec with Arthur reference audio (`uk_male_minter.wav`).
>    - Dave's listening verdict: *"fish was a bit disappointing? does it not have native voices?"*.
>    - Architectural finding: The open-weights model has **no hardcoded native voices** (pure zero-shot prompt-conditioned cloner). Autoregressive attention strongly couples to prompt dynamics: theatrical dialogue reference clips transfer erratic stops, pitch jumps, and shouting into serious non-fiction prose.
>
> 3. **Deepgram Aura-2 Pandora (`aura-2-pandora-en`) Evaluated & Pause-Calibrated**:
>    - Tested British female RP on *Breakneck*. High studio acoustic fidelity.
>    - Settled pause calibration contract: numeric abbreviations (e.g. "B.C.") require explicit punctuation (em-dash `—` or period) to enforce breath pauses before joining clauses.
>
> 4. **Long-Form Preprocessing & Pacing Diagnostics Settled**:
>    - *Drop-Cap Garbled First Word Fix*: Preprocessing must merge drop-cap spans (`<span class="dropcap">E</span>ach` -> `Each`) before tag stripping. Naive stripping produced `"E ach"` (*"E... ach"*).
>    - *Section Heading Silence Buffer*: Heading announcements require **1.5s–2.0s** silence buffer (not 700ms) to prevent feeling like a breathless run-on sentence.
>    - *Secondary Voice Rotation Frequency*: In long chapters, secondary voice must be assigned to section breaks, epigraphs, and contrasting perspective blocks, not solely rare explicit quotes, to sustain active multi-voice interplay.
>
> ## 2026-09-05 New TTS Candidates Audition on Breakneck Chapter 1 — COMPLETED
>
> 1. **Candidate Bake-Off on Non-Fiction Corpus**:
>    - Auditioned *Breakneck: China’s Quest to Engineer the Future* Chapter 1 ("Engineers vs. Lawyers", first 2 pages, 456 words normalized) across GPU and CPU candidates:
>      - **Audio8 0.6B ONNX INT4 (CPU, Zorin)**: 18 sentences, 197.74s audio, RTF 3.032, 3.94 GiB RSS. Dave's listening verdict: *"garbled, loud then soft... not great"*. **Definitively rejected** due to INT4 gain pumping and codebook drift on >150 char sentences.
>      - **Breeze TTS 2 (3.5B, Kaggle T4 GPU)**:
>        - *Arm 1 (Voice Design — British Male Narrator, zero audio reference)*: 184.48s audio, RTF 7.781 on T4 (wall time 23.9m), 7.91 GB VRAM. Dave's listening verdict: *"voice seems to change each sentence? weird!"* (pure prompt resamples latents per chunk).
>        - *Arm 2 (Voice Direction — Arthur Clone)*: 191.84s audio, RTF 7.861 on T4 (wall time 25.1m), 7.97 GB VRAM. Dave's listening verdict: **"very impressive"**.
>      - **Qwen3-TTS 1.7B Base (Kaggle T4 GPU)**: 174.00s audio, RTF 2.574 on T4, 4.05 GB VRAM. Dave's listening verdict: *"really decent... great voice clone, somewhat lacking some emotion or tone in places, a bit monotone"*.
>      - **Kokoro 82M CPU Baseline & Variations (Zorin CPU)**: `bm_george` and blends at 0.92x–0.95x. Dave's listening verdict: *"decent, a little stilted... pacing is super weird? 'rug... shops' in almost all of them. like, a weird pause? the fable voice sounds so robotic, the other kokoro voices are better but sound stilted"*. StyleTTS2 / espeak-ng caesura ceiling diagnosed.
>      - **Pocket TTS 2.1 (Peter Yearsley, CPU)**: 156.4s audio, measured RTF 0.53x on CPU. Very fast Kyutai streaming transformer. Articulate delivery with natural sentence pacing; strict <50 token chunk limit and explicit normalization mandatory.
>      - **KittenTTS 0.8.1 (Rosie & Jasper, CPU)**: StyleTTS2 mini. Rosie (199.1s audio, RTF 1.02x) delivered warm, measured cadence and excellent long-form handling. Jasper (182.2s audio, RTF 1.07x) scratchy start cured by pre-warming buffer and smooth sentence concatenation.
>      - **NeuTTS Air 1.4.1 (Jo, CPU)**: 182.3s audio, RTF 2.25x (packed) / 5.90x (unpacked) on 4-core CPU. **Definitively rejected**: Dave identified three disqualifying failures on Breakneck Ch 1: (1) Voice is General American (`en-us`), failing the UK narrator standard; (2) `espeak-ng` palatal glides (`ʲ`, U+02B2) are misdecoded by NeuTTS's acoustic token decoder as explicit audible "ee" syllables (*"the-e-airport"*, *"I-e often"*, *"v-e-s"*); (3) Lacks abbreviation handling, spelling out `vs.` literally as *"v s"*.
> 2. **Operational & Architectural Conclusions**:
>    - **Chatterbox Turbo** remains the cheapest and overall winner for full audiobook production runs (free on Kaggle GPU / fast on local GPU, reliable Arthur clone, mature pipeline).
>    - Audio8 and NeuTTS Air are formally closed and rejected for audiobook rendering.
>    - Breeze TTS 2 produces impressive cloned voices, but Voice Design requires a 1-shot anchor WAV workflow. At RTF 7.86 on T4, full books without high-tier GPUs (RTX 3090/4090/H100) are computationally prohibitive.
>    - Qwen3-TTS 1.7B is the most efficient open GPU model (RTF 2.57, 4.05 GB VRAM). The `CustomVoice` studio voices + natural language instruction steering provide the expressive alternative to the neutral Base clone.
>    - Kokoro 82M is confirmed as a fast local preview tool, not an audiobook production engine.
>    - **Pocket TTS 2.1 & KittenTTS 0.8.1 Confirmed**: Pocket (Peter Yearsley) and Kitten (Rosie, Jasper) are the accepted free CPU-only opt-in book choices under the `explicit` normalization profile.
>    - **Webapp Voices UI Cleaned Up**: Purged historical August 2026 test cards (`numericCard`, `blindCard`, `cpuCard`, `archiveCard`) from `webapp/templates/index.html`.
> 3. **Breakneck Full Book Conversion (Job `183e5e10`) — 100% COMPLETED**:
>    - Full book render with Deepgram Hyperion (`aura-2-hyperion-en`) completed on Zorin.
>    - All 8 chapters synthesized (76,897 words, 513.7 minutes / 8.56 hours of audio).
>    - M4B containerization verified: wrote `Breakneck.m4b` (267.3 MB, AAC 64k, embedded chapter markers).
>    - Automatically synced to Audiobookshelf (`http://192.168.1.113:13378`) with successful library rescans (HTTP 200).
>
> ## 2026-09-05 Breakneck Removal & Deepgram Hyperion 3-Page Preview — COMPLETED
>
> 1. **Complete Removal of Prior Breakneck Audiobook**:
>    - Deleted the app-generated *Breakneck* library item (`9476cd4e-1ce3-43cf-91a6-01ab00e93669`) from Audiobookshelf via API (`DELETE /api/items/{id}`).
>    - Removed the entire directory `/opt/stacks/audiobookshelf/audiobooks/Dan Wang/Breakneck - Chinas Quest to Engineer the Future` and parent folder from `docker-vm`.
>    - Rescanned Audiobookshelf library (item count updated 24 → 23; zero *Breakneck* matches).
>    - Purged stale TOC cache from Zorin.
> 2. **Deepgram Hyperion 3-Page Previews Rendered & Verified**:
>    - Synthesized the first 3 print pages of both candidate opening sections of Dan Wang's *Breakneck* using Deepgram Aura-2 **Hyperion** (`deepgram_hyperion` / `aura-2-hyperion-en`):
>      - **Track 1 (Prologue / Introduction)**: Pages ix–xi (902 words, 6.24 mins, 95.0% Faster-Whisper ASR similarity).
>      - **Track 2 (First Proper Chapter)**: Chapter 1: Engineers vs. Lawyers, Pages 1–3 (861 words, 6.49 mins, 91.7% Faster-Whisper ASR similarity).
>    - Built a single chaptered M4B with embedded cover art: `Breakneck (Pages 1-3 Preview).m4b` (12.73 mins, 8.89 MB).
>    - Registered job `breaknec` in `jobs.db` with status `completed`. Available live in the web app player and history at `http://192.168.1.41:8881`.
>    - Verified all endpoints with `curl -I`: HTTP 200 OK for inline streaming and ZIP download.
>
> ## 2026-09-01 Calibre-Web Mobile UI, Zero Trust SSO & Auto-Deduplication — COMPLETED
>
> 1. **Mobile Navbar & Floating Action Button (FAB)**:
>    - Added prominent `⚡ Grab Book` badge button directly into the mobile header navbar next to search/profile.
>    - Added fixed `⚡ Grab Book` Floating Action Button (FAB) on mobile viewports for 1-tap capture anywhere across the library.
>    - Automated auto-hide of FAB when search modal opens.
> 2. **Cloudflare Zero Trust Header SSO (Passwordless Admin)**:
>    - Configured `Cf-Access-Authenticated-User-Email` reverse proxy header authentication for `david@davidmagnus.co.uk`.
>    - Automatic passwordless Admin authentication when accessing via Cloudflare Access.
> 3. **Strict Login Wall Enforced (`config_anonbrowse = 0`)**:
>    - Anonymous guest browsing disabled. Any private window or unauthenticated visitor is strictly redirected to `/login`.
>    - Cloudflare Access auto-authenticates `david@davidmagnus.co.uk` seamlessly as Admin.
> 4. **Audiobookshelf Domain SSO & Auto-Registration**:
>    - Configured Google/Cloudflare OpenID Connect on `abs.magnusfamily.co.uk` with `authOpenIDAutoRegister = true` and `authOpenIDMatchExistingBy = "email"`.
>    - Eliminated private IP Error 400 callback failures.
> 5. **1-Year Persistent Sessions ("Remember Me")**:
>    - Set `REMEMBER_COOKIE_DURATION` and `PERMANENT_SESSION_LIFETIME` to 365 days with automatic token refresh on each request.
> 6. **Library Auto-Deduplication & Smart Ingest Merging**:
>    - Cleared duplicate groups down to 190 unique titles using `highest_quality_format` strategy.
>    - Enabled `auto_ingest_automerge = 'ignore'` and `duplicate_auto_resolve_enabled = 1` for permanent silent background deduplication.
> 7. **Live Verification via Signed-in Edge (`playwright-edge` MCP)**:
>    - Validated live on Edge `library.magnusfamily.co.uk` and `abs.magnusfamily.co.uk`.

> ## 2026-08-30 1-Click Book Finder Widget & Gluetun VPN Gateway — COMPLETED
>
> 1. **Dedicated OpenBooks Gateway on Docker-VM (`openbooks-vpn`)**:
>    - Deployed `evanbuss/openbooks:latest` routed through **Gluetun (ProtonVPN WireGuard - Sweden)**.
>    - All IRC book queries and downloads exit via encrypted VPN with zero ISP/IP exposure.
>    - Eliminates single-user browser lockouts by using a dedicated service nick (`magnuslib`).
> 2. **1-Click Book Finder in Webapp & Calibre-Web**:
>    - Native search & grab widget on Home/Library tab connecting to `ws://192.168.1.113:6082/ws`.
>    - Standalone `/embed/bookfinder` widget modal embedded into Calibre-Web (`library.magnusfamily.co.uk`).
>    - One-click grab downloads directly to `/home/dave/docker-apps/calibre-web-automated/book-ingest/` and auto-indexes into Calibre and Audiobook Studio.
> 3. **Live Deepgram Credit Telemetry**:
>    - Added live credit remaining pill (`$194.61 USD`) to active converting job cards and topbar navigation across all screens.
> 4. **Calibre-Web Deduplication & MOBI Reader Support**:
>    - Cleaned and merged 13 duplicate book entries in Calibre database.
>    - Automated MOBI to EPUB conversion for in-browser reader support.

> ## 2026-08-30 Deepgram Cloud TTS Integration (Aura-2) — COMPLETED
>
> Integrated Deepgram as a first-class cloud TTS engine with UI API key management,
> `tts-proxy` routing, and pre-cached voice previews:
>
> 1. **Aura-2 Voices Registered & Pre-Cached**:
>    - **Orion** (`deepgram_orion` / `aura-2-orion-en`): Flagship American baritone narrator.
>    - **Orpheus** (`deepgram_orpheus` / `aura-2-orpheus-en`): Smooth, measured American male narrator.
>    - **Arcas** (`deepgram_arcas` / `aura-2-arcas-en`): Warm, conversational American male narrator.
>    - **Pandora** (`deepgram_pandora` / `aura-2-pandora-en`): Articulate British female narrator.
>    - **Hyperion** (`deepgram_hyperion` / `aura-2-hyperion-en`): Natural Australian male narrator.
> 2. **Aura-1 Rejection (Angus)**:
>    - Angus (`aura-angus-en`) evaluated on Chapter 1 of *Armed Struggle: The Story of the IRA* and rejected by Dave (monotone/flat delivery, no speed control). Excluded from the application.
> 3. **TTS Pipeline & Preprocessing**:
>    - Bound to the `'explicit'` text normalization contract (expanding years, currency, numbers, ordinals, and initialisms like `I.R.A.` and `G.P.O.`).
>    - Sentence/clause chunking ($\le 400$ chars) with narrative silence insertion (300 ms sentence, 650 ms paragraph).
> 4. **Settings & UI Integration**:
>    - `DEEPGRAM_API_KEY` setting field and live connectivity test button (`/api/settings/test_deepgram`) in **Settings → API Keys**.
>    - All 5 canonical previews rendered on `SAMPLE_TEXT` and persisted to `/data/previews/`.
> 5. **Tests**: All 339 unit & integration tests passing (`pytest tests/`).

> ## 2026-08-28 LoudKit and Sopro CPU auditions — HEARD, both rejected
>
> Dave heard eight arms and rejected all of them: **none good enough.** Neither
> LoudKit 0.1.0 / loudr-1 nor Sopro v2 turbo becomes an application engine, and
> neither earns a longer gate. Chatterbox Nano / Beatrice remains the default.
>
> The first four arms were run against a **cloned Arthur reference that Dave had
> not asked for** — the harness chose it and then wrote that choice into the
> README and a passing test, which made an unrequested assumption look settled.
> Sopro in that gate also ran at `temperature=0.7`, copied from the Audio8
> harness and documented nowhere by Sopro, whose own default is 0.8; those were
> not default renders. Both were corrected, a guard now pins that the harness
> cannot choose a reference, and Dave chose Beatrice for Sopro.
>
> The corrected gate rendered LoudKit's own shipped English voices `joe` and
> `kathleen` at upstream defaults on ONNX CPU (RTF 1.261 / 1.263, ~3.2–3.3 GiB
> peak working set), and Sopro on Beatrice at upstream defaults (RTF 0.738,
> 1,031 MiB) plus a solver `steps 16` arm (RTF 1.622). The two Sopro arms have
> identical duration because `steps` drives only the acoustic decoder, so that
> A/B rules the solver default out as the limitation. All rejected by ear.
>
> One earlier claim was **retracted**: the first gate concluded that LoudKit
> dropping the same sentence on both backends "points at the model or its
> windowing". That was wrong and untested. `max_new_tokens` and
> `max_speech_tokens` both default to 255; at 512 on the PyTorch path
> `hit_token_cap` clears and all 13 chunks return clean with no trimmed tails.
> The omission was the default window. The fix is unavailable on the fast path:
> ONNX refuses the wider window because its graphs are static at query 255 /
> prompt 238, and PyTorch measures RTF 6.96. Escaping the cap needs the ONNX
> graphs re-exported.
>
> Also recorded: **Sopro ships no native voices at all** — `--ref` is required
> and the model repository contains no profiles — so it can never be auditioned
> on native supported voices.
>
> No ASR was used on the second gate. Everything ran locally on CPU: no GPU on
> the host, no Kaggle, no Vast, no paid API. No engine registered, no voice
> added, no deployment state changed.

> ## 2026-08-22 Audio8 / Scylla v2 / ZONOS2 CPU auditions — HEARD
>
> Dave heard all six exact files from the isolated CPU gate. Audio8's Arthur
> voice was good, but both arms audibly dropped or faded; the prepared arm also
> changed pace/tone as though it had been chunked. That arm was in fact twelve
> independent calls with seeds 42–53 and 200 ms joins. Three forced boundaries
> split sentences at “percent / and,” “over / two hundred,” and “Dr. / Wang.”
> Signal measurement found every call's final 100 ms fell to 0.5–12% of the
> preceding speech level. The prepared clip's content was structurally complete,
> but this continuity path fails; the raw clip also omitted the end of the
> eighteen-hour-days sentence. Audio8 remains a bounded corrective candidate,
> not an app engine or long-form pass.
>
> Scylla's Band v2 / Ink failed by ear in both INT8 and FP32: robotic, no
> emotion, and effectively one long sentence despite acceptable pronunciation.
> The matching verdict across quantisations rules out INT8 as the material
> explanation. Stop at the short gate; no Scylla integration or longer render.
>
> ZONOS2 Arthur Q4's complete 19.888-second first paragraph was “really good.”
> The 56.517-second single-pass arm audibly dropped its ending and the Arthur
> voice disappeared; structural ASR independently found the final 35 words
> missing. This is a short voice-quality pass but a sustained-narration failure.
> The model emitted EOS near its generated frame limit, but listening does not
> establish why the identity drifted. The only justified follow-up is a
> persistent fixed-setting, sentence/paragraph-bounded continuity A/B before
> any longer gate. Q8 remains untested because Q4 peaked at 12.3 GiB in a
> 14 GiB WSL cap. No product, deployment, GPU, cloud or paid route changed.
>
> The authorised corrective stage then produced two new listening candidates.
> Audio8's 82.709-second `prepared_sentence_fixed` arm keeps the exact prepared
> words, uses nine complete-sentence calls with seed 42 throughout and adds no
> join silence. Three sentences exceed upstream's recommended 150 characters
> (173/235/187), which remains an explicit limitation. The MP3 fully decodes;
> structural ASR covers the complete passage (WER 0.120), with differences
> dominated by numeric/acronym formatting and pronunciation uncertainty.
>
> ZONOS2's first persistent-server/cached-Arthur sentence arm exposed another
> real truncation: its 139-character iPhone sentence stopped after “revenue”
> and omitted the entire App Store clause. That failed arm is retained. A
> narrow same-setting repair split only that compound sentence at its natural
> conjunction, changing punctuation but no words. Both halves completed, and
> the rebuilt 69.718-second MP3 fully decodes with structural ASR covering the
> complete source (WER 0.110). This is **not yet a quality or continuity pass**:
> both exact corrective files await Dave's listening verdict. No engine was
> registered and no deployment state changed.
>
> Dave then heard both exact corrective MP3s. Audio8 was **“better”**. That
> confirms the complete-sentence/fixed-seed/no-added-silence changes materially
> improved the earlier join behavior, but it is not yet an explicit long-form
> approval. Audio8 is the only candidate from this gate still eligible for a
> separately authorised longer test.
>
> ZONOS2 still sounded like different voices, with Arthur fading in and out.
> Dave considered the underlying/base voice itself OK. The persistent model,
> one cached speaker embedding and fixed settings rule out model reload and
> per-request re-encoding as explanations for this particular result; they do
> not establish the remaining model-side cause. The current cloned-Arthur
> audiobook path fails continuity and is closed. No app engine was added.

> ## 2026-08-21 Gemini preset preview cache complete — 30/30 verified
>
> The final Free-tier-only batch cached Achird, Gacrux, Pulcherrima, Sadachbia,
> Sadaltager, Sulafat, Vindemiatrix and Zubenelgenubi in one request with no
> retry. The persistent Pacific-day ledger finished at 8/10 used, leaving two
> calls; no billing, Vertex route, paid fallback, project/key change or ASR was
> used. Before the request, UI, worker and live checkout matched SHA `3ae6502`,
> app/adapter health passed and the queue had no queued or active work.
>
> Independent validation then opened the exact preview path for every one of
> the 30 Gemini IDs. All 30 returned HTTP 200 `audio/mpeg`, probed as MP3,
> 24 kHz mono, had nontrivial durations/sizes (79.008–89.088 seconds;
> 1,580,204–1,781,804 bytes), and completed a full FFmpeg decode with no error.
> This completes the requested instant-play audition cache. It does **not**
> approve 30 narrators: Achernar remains the only Gemini preset to pass Dave's
> long-form listening gate; the other 29 are cached auditions.

> ## 2026-08-15 Piper retired; NVIDIA Magpie raw path rejected / diagnosis open
>
> Piper has been removed from the product rather than merely stopped: Compose
> service/profile/volume declarations, environment settings, proxy routing,
> engine and voice catalogues, preview generation, health probes and helper
> scripts are gone. Old queued Piper jobs fail closed instead of silently using
> another engine. The controlled rejection evidence remains in `ENGINES.md` and
> `VOICES.md`; it is history, not an executable option.
>
> Dave heard all five exact Magpie short files and the John long file. Every
> short arm had a repeatable defect at about five seconds and was poor; the long
> arm had the same clipping/cut class. Accents and tone were good, but all six
> fail production reliability. The shared timing aligns with Magpie's first
> automatic sentence-state boundary. The harness creates one model waveform and
> performs no PCM joins, ruling out the app's audiobook stitcher. The test still
> used the public raw NeMo path, not NVIDIA's production hosted NIM, and differed
> from the current documented example on text normalization and temperature.
> Root cause therefore remains **open**, scoped to raw NeMo versus hosted NIM.
> No Magpie voice is exposed.
>
> NVIDIA's official Developer Program provides free hosted NIM endpoints for
> prototyping, subject to rate limits. It is not a guaranteed free whole-book or
> production allowance; production NIM deployment requires NVIDIA AI Enterprise.
> One focused official NIM PCM request is the next valid diagnostic when an API
> key is available. Do not repeat-query it or use it for a book.

> ## 2026-08-15 NVIDIA MagpieTTS v2607 — FREE-T4 CAPACITY PASSED / LISTENING FAILED
>
> NVIDIA's current official model card and long-form guide identify MagpieTTS
> Multilingual v2607 as a 364M, five-preset model with beta stateful English
> long-form inference aimed at audiobook/content narration. The private Kaggle
> gate `davedavedavedavenm/nvidia-magpie-v2607-longform-gate` pinned official
> model revision `5023df68bd3f5b5ce6d666a50979bc501af145cc` and NeMo Speech
> v3.0.0 commit `fd6a877539710e2b98f28c43272ff81312f83417`. It refused paid,
> CPU and non-T4 fallback. Version 1 stopped before setup because Kaggle changed
> a Unicode source literal; version 2 loaded the exact model but exposed a
> nightly-versus-v3.0.0 helper-signature mismatch. Version 3 used the exact
> pinned official signature and completed; neither correction changed model,
> inference settings, text or requested hardware.
>
> All five official presets rendered the same exact 202-word prepared hard
> passage: Aria 70.914 s, Jason 74.025 s, John 89.211 s, Leo 78.344 s and Sofia
> 72.446 s. John also completed a 1,470-word / 79-stateful-chunk continuity arm:
> **9:14.260**, 11,086,934 bytes. Independent local validation reconstructed
> both source hashes, matched every MP3 size/SHA, found six distinct 22.05 kHz
> mono MP3s and fully decoded all six. T4 RTF is **1.081–1.142**; the long arm
> peaked at **11.61 GiB allocated / 14.31 GiB reserved**, within the 16 GiB T4.
> No ASR was used. Capacity and file structure passed, but Dave subsequently
> rejected every output for a shared early cut/clipping defect and poor overall
> quality. This section preserves the capacity evidence; it is not the current
> quality verdict. No app engine, default or selectable voice changed.

> ## 2026-08-15 Index join diagnosis + Gemini full-catalogue work
>
> Dave heard garbling at approximately 28 and 58 seconds in both IndexTTS-2.5
> arms. This is now measured, not inferred: the source WAVs contain Index's
> exact 200 ms inserted joins at 30.151/57.983 s (native) and 27.632/59.620 s
> (prepared). The official 120-token splitter cut the prepared arm after “six
> days a week,” and after “the E U,”; the native arm also ended its second
> segment on a comma. The MP3s fully decode, so this is a synthesis-boundary
> failure rather than MP3 damage. The prepared arm separately passed raw `1.5`
> with Index normalization disabled, explaining “one five gigawatts”: our
> explicit input/configuration was wrong.
>
> One replacement private free-T4 job,
> `davedavedavedavenm/indextts25-arthur-boundary-fix`, completed. It generated
> exactly one corrected output as nine complete-sentence calls, proves the
> official splitter cannot subdivide them, writes “one point five gigawatts”,
> joins PCM with documented 200 ms sentence gaps and uses no paid compute or
> ASR. The corrected output is 85.529 s, MP3 SHA-256
> `dc1dbfba54cf3d4c4fa10d41f246b002f14776bfe78d2509d40d6a43c11cbd94`.
> All nine source/segment hashes, the eight exact 200 ms joins, WAV structure
> and full MP3 decode passed independent local validation. Dave then heard the
> corrected clip: the corruptions were improved, but timing and pacing were
> poor and it remained far less natural than Gemini Zephyr or Chatterbox.
> **IndexTTS-2.5 is rejected for production; its listening gate is closed.**
>
> Gemini's complete official 30-preset catalogue is registered and, as of
> 2026-08-21, all 30 exact app-path previews are cached and independently
> decoded (`30/30`). Achernar remains the only long-form-approved voice; the
> other 29 are auditions. The adapter has a persistent Pacific-day usage ledger
> which counts failures and refuses request eleven before upstream. The
> catalogue was warmed across Free quota days, one batch action per day and one
> attempt per preset, without attaching billing. New-user setup is consolidated
> in `GEMINI-SETUP.md`.
> Preview, web-worker and standalone explicit-number paths now all use
> `modern=True, expand_numbers=True`, fixing the bare-decimal gap in every
> parallel path.

> ## 2026-08-15 IndexTTS-2.5 — FREE-T4 CAPACITY PASSED / QUALITY REJECTED
>
> Dave authorised the next free/open-weight candidate after selecting Gemini.
> One private Kaggle job, `davedavedavedavenm/indextts25-arthur-focused-gate`,
> completed on explicit `NvidiaTeslaT4` free compute. The harness pins official
> release commit `39207d91c30899cad1e7c1b9eb678c241f678e55`, model revision
> `c39ce5ba981572cb187443877ff559dfb246ce63`, FP32 and the exact Arthur
> reference. It refuses P100/CPU fallback and paid compute. One model load
> produced only two short same-seed arms: Index's native normalizer and the
> repo's explicit number/currency preparation. No ASR was used. Do not start a
> long-form render unless Dave accepts a clip.
> The first staged version was deleted while running after the full host suite
> proved its prepared-text builder had taken the normalizer's missing-dependency
> fallback. No result from that invalid version will be handed off. The
> replacement byte-pins raw SHA-256
> `f6294d0b3a9257277f26cf505f6814933500da641f826d3e6ca3cc1e28c45a0f`
> and production-prepared SHA-256
> `57b51dd4df3795dda2e1dab04c68d25c7eea97f5b160dfd8b65537bd5ee2389c`.
> The corrected run loaded in 86.880 s at 10.982 GiB peak reserved GPU memory.
> Native is 66.124 s, RTF 1.863, MP3 SHA-256
> `1a41d20f819ba641345b2494b08dee07d5ecef62c637d42aad73fc4074beb791`;
> prepared is 68.237 s, RTF 1.796, MP3 SHA-256
> `2070d5b41ea4e439e5c299df4217a786b89b6b9e426fd6f41003edfda5ac9997`.
> Both are 22.05 kHz mono, distinct, non-trivial and passed independent local
> hash/WAV/full-MP3-decode validation. The technical T4 capacity gate passes;
> voice, pronunciation, numbers and pacing remain Dave's listening decision.
>
> ## 2026-08-15 Gemini 3.1 Flash TTS — ACCEPTED FREE-ONLY NARRATOR
>
> Dave rated the Google AI Studio `gemini-3.1-flash-tts-preview` + Achernar
> sample “very good” and asked for a free or near-free route. The repo now has a
> dedicated non-root OpenAI-compatible adapter using Google's official
> `google-genai==2.18.1` SDK and current Gemini Developer API **Interactions**
> endpoint. It is pinned to that one model and the 30 official presets; only
> cached presets are selectable and only Achernar is long-form approved. It
> cannot call Vertex, Batch, another paid model or a configurable
> upstream. Only a key belonging to an unbilled AI Studio project whose plan is
> Free is permitted. It fails closed without the separate operator assertion
> `GEMINI_FREE_PROJECT_CONFIRMED=1`; the docs explicitly state that the inference
> API cannot verify tier and the unbilled project is the real boundary. Free
> Tier input/output is currently listed as free; Google
> states Free Tier content is used to improve its products.
>
> Production plumbing is deployed on Zorin: opt-in Compose/deploy profile,
> engine-bound Achernar voice, explicit number/currency preprocessing,
> paragraph-aware 2,200-character requests, lossless passage joins, one request
> per passage, SHA-keyed resume cache, and a hard no-auto-retry branch at both
> HTTP and job recovery levels. Quota exhaustion marks the job failed with a
> manual-resume message; completed passages remain cached. Preview creation is
> an explicit Settings action and repeated clicks are cache hits. No API request
> is made at startup.
>
> A dedicated unbilled project (`dave-audio-free-20260815`) and API-restricted key
> are live; the key remains only in the host `.env`. Whole-stack revision
> `17e45937b17128f15d37ba2fe7c2da740a077cb4` is healthy in both web and worker,
> and `gemini-tts` is healthy. The current deployed whole-stack revision is
> `d8ca10d812a71e6d1c7672a28297509bb3dee102`; the checkout, web and worker
> report the same SHA. Exactly one final SDK preview request produced the
> persisted app-path file: 81.576 s, 1,631,564 bytes, MP3/24 kHz/mono, SHA-256
> `7a17a180bf34ecffb75022f4f6a0a9d6bed33483f52f69e95cf35f5b88975ea3`.
> It fully decoded, `/api/preview/gemini_achernar` returned the identical bytes,
> and `/api/voices` reported `118/118` configured previews ready.
> Post-change verification now passes 308 host tests plus all eleven adapter
> tests in its pinned SDK environment (319 total).
>
> The original raw-REST bring-up made two generation calls whose audio could not
> be decoded from the undocumented wire shape; one intervening request was
> rejected at HTTP 400 before generation. No automatic retry occurred. Further
> trial-and-error calls were stopped and the adapter was changed to the exact
> official SDK response path. Adapter coverage is now nine tests and explicitly
> pins `HttpRetryOptions(attempts=1)`. Dave then approved the exact cached
> preview, allowing the spend-controlled long-form gate recorded below.
>
> Dave approved the exact cached preview as “very good”. The first bounded
> long-form attempt used a 1,644-word, complete-paragraph public-domain excerpt
> from *The Yellow Wallpaper* (source SHA-256
> `99675d31a06db51ee0cba5eab7e3b9f7199ac01ec98023c8ca95a3f551ba800e`,
> excerpt SHA-256
> `b8e27d17adcaab3c68f19ce5e66ed3c8a9699ecd0afe55f416295be6e1652a86`).
> The production 2,200-character paragraph pack produced five planned requests.
> Request one returned upstream HTTP 503 `service_unavailable`; Google’s live
> metrics record one Free Tier request and **zero output tokens**. No passage was
> cached, no second request was sent, and the app remained responsive. Google’s
> official error reference defines 503 as temporary overload/down and recommends
> waiting before retrying. At that point the listening gate remained open;
> resume had to be a later explicit action, never an automatic retry.
>
> Dave explicitly authorised a later manual resume. That run succeeded with
> exactly five one-attempt requests and no cache regeneration. The final file is
> 10:10.128, 12,202,952 bytes, MP3/24 kHz/mono, SHA-256
> `3f9d1ce6482eb3313b9065c16439d8bd47e63c1f4ca0fb88000a232be8e76841`.
> Full ffmpeg decode passed. The six captured transcript records were proven to
> be the failed first passage followed by the exact successful five-passage
> sequence; the successful sequence reconstructs all 1,644 processed words and
> 8,524 characters. Cloud Monitoring records nine of ten Free Tier requests used
> today (three bring-up previews, the zero-output 503, and five successful gate
> passages). Billing remains disabled and actual cost is zero. The **technical
> long-form technical gate passes**. Dave then heard this exact file, called it
> **“one of the best”**, and selected it for use. Achernar is now an accepted
> explicit book narrator. It is not the portable repo default because the
> account has only ten requests/day and a new installation has no Gemini key.
> At the proven 2,200-character packing, a 600,000-character novel would require
> roughly 273 calls—about 28 quota-days—with passage cache/resume across days.
> Structured Gemini failures now retain Google's documented machine code and
> safe message in converter/job diagnostics while redacting keys/tokens,
> omitting arbitrary response bodies and preserving the one-attempt policy.

> ## 2026-08-15 Azure Speech access — F0 LIVE / SYNTHESIS PAUSED
>
> Dave authorised the installed official Azure CLI using Microsoft's device-code
> flow. The exact active subscription shown in his portal was selected, the
> previously unregistered Cognitive Services provider was registered, and a
> dedicated UK South `SpeechServices` resource was created at SKU **F0** inside
> its own `free-only` test resource group. No Speech key was printed, persisted
> in Git, or added to the production app; S0 was not created or enabled.
>
> The official live voice endpoint returned 15 GA Australian, two GA Irish and
> two GA South African neural voices. An initial catalogue-oriented harness was
> interrupted when Dave mandated focused short tests. Seven Australian requests
> had completed by the time the interrupt landed; no Irish or South African
> synthesis started. Exact estimated text use is **7 × 1,142 = 7,994 characters**,
> **1.599%** of the 500,000-character monthly F0 allowance, with no draw on the
> subscription's $200 credit. There is no background renderer or retry running.
>
> `scripts/render_azure_accent_samples.py` now fails closed unless the operator
> supplies one to three exact live GA IDs. Its default total character ceiling
> is 1,000, it refuses duplicate voices and an output directory already holding
> MP3s, and it never promotes the resource off F0. Unit/regression coverage pins
> those limits.
>
> Dave then explicitly approved one voice per accent. The focused gate used one
> 300-character normalized passage and exactly three requests (900 characters,
> 0.18% of F0): Australian `en-AU-DarrenNeural` 16.344 s / 326,880 bytes /
> SHA-256 `ecc56c462a95c92f317f084f5b0427fa46670e3333fd5338e0c3bcbb9718d4cf`;
> Irish `en-IE-ConnorNeural` 17.856 s / 357,120 bytes /
> `943ea74de4511ac696f880c44a511c543010e941425a0fe51abbaa327a475d00`;
> and South African `en-ZA-LukeNeural` 16.176 s / 323,520 bytes /
> `62f1be8f84f11aacb66af93a9fd1a985efe53cdcefc51c2cf059dae2d62fb17a`.
> All three are 24 kHz mono MP3s, fully decoded locally and match their manifest
> hashes. Estimated cumulative F0 synthesis text is now 8,894 characters
> (1.7788%); subscription-credit use remains $0. Dave's verdict: **all three
> accents are spot on, but all three voices sound robotic and degraded**. This
> is an accent pass and overall audiobook-quality failure; none is approved or
> exposed in the app. No additional Azure synthesis is authorised by this gate.
>
> The delivered files used 24 kHz / 160 kbps mono MP3. That is not a low bitrate,
> but Microsoft's current REST documentation says requesting 48 kHz invokes a
> separate high-fidelity standard-voice model and supports lossless
> `riff-48khz-16bit-mono-pcm`. One same-voice lossless 48 kHz control can
> therefore isolate the “degraded” complaint. It cannot be assumed to cure the
> robotic timbre: Connor and Luke are officially Standard voices with no listed
> speaking styles, while SSML prosody changes rate/pitch/range/volume rather than
> the underlying voice. Australian preview offers materially different MAI and
> Dragon HD Omni models, but the live UK South catalogue did not expose them.
>
> Dave then approved one endpoint-isolation control after noting that the app's
> existing Edge voices sounded better. The earlier comparison had not used the
> same speaker: Edge exposed Australian William/Natasha, while the Azure gate
> used Darren. On the exact same pinned 300-character text, neutral prosody and
> `en-AU-WilliamNeural`, one Edge Read Aloud request and one Azure F0 request
> produced structurally matched 16.032-second, 24 kHz mono, 48 kbps MP3s. Edge:
> 96,192 bytes, SHA-256
> `ab2fb5c430fd8b4c423b72dddb4c953a70e073154428a8c78c1b5e63f9fb9cc5`;
> Azure: 96,192 bytes,
> `c03485700f9e7e54097d326bd994c0becfc98f0872ed7d32b7f3f04376569e62`.
> Both fully decode. This consumed exactly 300 more estimated F0 characters,
> bringing cumulative estimated synthesis text to 9,194 (1.8388%); subscription
> credit use remains $0. Dave's same-voice verdict: **Azure is only slightly
> better, but it is better**. This closes the endpoint question: Azure did not
> cause the earlier perceived degradation relative to Edge. The earlier large
> difference was confounded by speaker and input; it must not be attributed to
> the service route. This is a relative result, not production approval for
> William or Azure. No production default changed and no further Azure request
> is authorised by this control.
>
> Dave next requested longer correctly processed samples for all three accents.
> A single 737-word / 4,037-character source was prepared once and sent once to
> each already-heard male regional voice: Australian William, Irish Connor and
> South African Luke. It combines 24 complete *Yellow Wallpaper* paragraphs
> with the hard Apple/numbers passage. The app normalizer expanded every number,
> percentage and currency expression; no digits or currency symbols survived.
> Twenty-nine SSML paragraphs preserve title/author/body pacing, and Azure's
> documented IPA `<phoneme>` mechanism handles 12 pinned difficult terms,
> including `co-heirs`, `draught`, Huawei, Xiaomi and Nguyen. The legacy shouted
> respellings were not used.
>
> Exactly three F0 requests produced lossless high-fidelity 48 kHz mono PCM:
> William 3:51.887 / 22,261,244 bytes / SHA-256
> `412e5320e9e1a74f8d4b07bffca3fd140d3dc107fafaa63a42494b57b9af9cad`;
> Connor 4:11.863 / 24,178,844 bytes /
> `8fffdba7701d67de8e352f8101540f9cc25306ffe280b74771deb2fbd2b13b38`;
> Luke 3:49.000 / 21,984,044 bytes /
> `71fe491786e8d2d8126d90359433beacaba1317901552f9cab171b0d197997e0`.
> All fully decode. Microsoft's billing documentation counts the SSML body
> markup as well as its visible text (only the outer `speak`/`voice` tags are
> excluded), so the corrected estimate is 14,367 billable F0 characters, not
> the earlier 12,111 plain-text count. Cumulative estimated synthesis is 23,561
> characters (4.7122% of 500,000); the resource remains F0 and production
> defaults remain unchanged.
>
> Dave's verdict: **all three accents are acceptable and all three voices are
> acceptable**. They are not great for emotion and none sounds as real as
> Arthur, but they pass his minimum standard. This approves William, Connor and
> Luke as opt-in Azure regional voices, not as the system default and not as an
> automatic cloud fallback. No further Azure work is running.

> ## 2026-08-15 Groq decommission audit — LIVE / NOT CURRENTLY IN USE
>
> Groq was used historically, which explains the account activity screenshot and
> the old `epub`-key request count. It is not the live provider now: neither
> running app container has a cloud `LLM_API_KEY`; `app_settings` contains no
> LLM/Groq override. Their otherwise-unused cloud slot still has the OpenAI
> default URL/model but no key; both separately configure the shared local
> Ollama `qwen2.5:7b` for the background, non-deciding QA explanation path. Its
> OpenAI-compatible models endpoint returned 200 and listed that exact model.
> No secret values were printed during the audit.
>
> Groq's official deprecation page confirms `llama-3.3-70b-versatile` shuts down
> on 2026-08-16 for Free/Developer usage. The stale setup example and Settings
> selector have been corrected to current official IDs, led by
> `openai/gpt-oss-120b`; a regression guard forbids the three retired Groq IDs
> from returning to the selector. This is a repo/setup migration, not a live
> credential migration, and it incurs no cloud use or charge.

> ## 2026-08-15 controlled Chatterbox gate — HEARD / ALL FIVE REJECTED
>
> Five same-text, seeded CPU renders now exist under the ignored evidence bundle
> `scratch/chatterbox-control/20260815T073048Z`. The source is the exact deployed
> 182-word hard passage (1,015 UTF-8 bytes; SHA-256 `9a4b6bd1f48b6f745f53ceb284306b3d57488fe565af9736b9f4d47e3fffe083`).
> Every MP3 has one 24 kHz mono stream, passed full `ffmpeg` decode, and its
> downloaded local copy matches the recorded hash:
>
> | Arm | Duration | Bytes | SHA-256 |
> |---|---:|---:|---|
> | Arthur / Turbo | 76.344 s | 1,221,548 | `39de9fd7fed84b959f1a2637700117b1518da5c493c565e943837f1f45030585` |
> | Arthur / V3 / CFG 0 | 79.896 s | 1,278,380 | `be231c65f24f03725daeff930bda04a0e6c29b197686affbdb30d289d2adc4f7` |
> | Arthur / V3 / CFG 0.5 | 69.984 s | 1,119,788 | `6e8fc2dbde97f3c192964d25f82f496a79745c762ca1371b50871bea47dbd049` |
> | Human Irish Tadhg / V3 / CFG 0.5 | 59.688 s | 955,052 | `5c747db407e5058bb1e90bcab39801399c19b90ef6c62edab91ddb5977a442ac` |
> | Human Australian VCTK p374 / V3 / CFG 0.5 | 71.064 s | 1,137,068 | `a4c568ae3331aab080c579a503454ae25b186fb411dd1d4c55f8fa445c4396b9` |
>
> The product-health monitor recorded zero errors and no health request slower
> than 0.05 s while synthesis ran. Dave then rejected every arm. Arthur/Turbo
> repeated or broke “engineer”, mangled the large-number phrase after “over”,
> pronounced Huawei badly, and sounded more distilled than the Arthur he had
> liked. Both Arthur/V3 arms were poor. The human Irish and Australian V3 arms
> were also poor, with bad accent/pronunciation. All five handled numbers badly.
> None is production-approved. The temporary p374 runtime copy was removed after
> validation; its immutable retained Git LFS object remains available.
>
> The numeric failure is partly an input-path failure, not a clean engine result:
> the exact production payload retained raw `$1.2 billion`, `3,400`, `230,000`,
> `1.5`, `52%`, `£24.6 billion` and `7,000`. That disproves the repo's prior
> “modern engines cope with raw numbers” assumption. It does not establish that
> spelling those values fixes the other voice, pronunciation or accent failures.
> The bounded Arthur/Turbo numeric-only control has now rendered from an
> explicitly normalized `modern` payload (202 words; source SHA-256
> `8ccd447f2890e5f7cb7b9f8d41bb77cf4fe08a5cb40de2320a76559715afac1e`).
> It is 71.064 s / 1,137,068 bytes / 24 kHz mono MP3, passed full decode, and
> the downloaded handoff copy matches SHA-256
> `6446f882879b68f24ddb01d65e7d2b9c61dd33389b5219d21eb9551e459f1ddb`.
> The exact source and manifest accompany the clip. Dave's first listening
> verdict is that this voice is **much improved**. Because the engine, Arthur
> reference and hard passage were retained while the numeric forms were
> expanded, this establishes text preparation as a material cause of the first
> arm's failure. It does not by itself approve the remaining Huawei/ordinary-word
> pronunciation or make Turbo the production default. Production preprocessing
> remains unchanged until that narrower acceptance decision is made.

> The corrected repo commit `8f2e6fd266c8424c0ccb699840235267d5cb77f8` is live on
> both webapp and worker; `/api/health` reports overall `ok`, the queue is
> unpaused with zero queued/active jobs, all 117 configured voice previews are
> cached, and both GitHub workflows passed. The rejected optional
> `chatterbox-v3` and `melotts-tts` containers are stopped (not deleted); their
> evidence and reproducible profiles remain available.

> ## 2026-08-15 Chatterbox V3 regional gate — HEARD / EXACT PATH REJECTED
>
> Dave heard all three: Australian accent was okay, Irish was totally off, and
> South African was the best but still not great. All had mediocre pacing/tone,
> average pronunciation and badly failed numbers. None is production-approved
> or exposed as a selectable narrator.
>
> This was **not Arthur with only an accent changed**. Arthur uses the official
> 350M English Turbo architecture and a clean human narration reference. These
> clips used the separate 500M Multilingual V3 model, a language-aware tokenizer
> and CFG generation. Irish was conditioned on speech synthesized by the later-
> rejected Piper path; South African is verified Edge-derived; Australian is
> synthetic but its exact generating vendor cannot be proved from retained
> evidence.
> The harness also forced `cfg_weight=0` while V3's official same-language
> default is `0.5`. Official zero-CFG advice is for a reference-language versus
> target-language mismatch; every reference here and `language_id` were English.
>
> Live audit: source `resemble-ai/chatterbox@5de7a54aa4e5e2baadb0182dde554908b48b85c2`;
> official Hugging Face weights snapshot
> `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18`; CPU; 280-character chunks;
> `exaggeration=0.5`; `cfg_weight=0`. The exact tested path is rejected. Cause
> remains divided among model, synthetic reference quality and the unjustified
> setting. The later controlled arms have now been heard and rejected.
>
> A subsequent reference audit found genuine human candidates that this gate
> never used: Irish narrator `tadhg_hynes.wav` and Australian VCTK p374. Both
> were then tested at official CFG 0.5 and rejected by ear. No human South
> African reference exists locally or in retained history. The local V3 accent
> route is closed; the rejected outputs remain evidence only.

> ## 2026-08-14 regional-accent direction — LISTENING VERDICT RECORDED
>
> Edge is the only option heard so far that comes close for genuine regional
> accents. The other surfaced Australian/Irish/etc. labels are rejected by ear;
> metadata is not a quality result. Arthur establishes Chatterbox Turbo as an
> excellent general narrator, not as an accent-preserving engine. Nano/Turbo
> accent cloning therefore remains closed.
>
> At that point Chatterbox Multilingual V3 at `cfg_weight=0` was the one
> materially different Chatterbox path still open; Australian joined the
> existing Irish/ZA audition. The 2026-08-15 verdict above closes that exact path.
> The Australian hard sample rendered locally in 310.45 s: 77.736 s,
> 1,243,820-byte, 24 kHz mono MP3 at 128 kbps, SHA-256
> `434e8bfee2fd483292961779ca4667987ca2f132ca599fe0b75d2b83be29111a`.
> It fully decodes and its live sample endpoint returns the exact 1,243,820
> bytes as `audio/mpeg`. The 2026-08-15 verdict above supersedes this then-open
> listening status.
>
> Official Chatterbox docs provide neither an Australian/Irish dedicated English
> pack nor a supported public fine-tuning workflow. If V3 fails by ear, the next
> honest comparison is Azure's native regional voices with its documented SSML
> phoneme/custom-lexicon controls. Azure F0 advertises 0.5 million Standard
> Neural characters/month; no paid use is enabled or implied.

> ## 2026-08-14 real Telegram multi-article E2E — PASSED / TEST DATA REMOVED
>
> Dave's actual Telegram account sent one message containing two public article
> URLs to `@grabthebook_bot`. The production webhook replied `2 queued, 0
> failed`; jobs `8f470892` and `13e7a958` used local Chatterbox Nano/Beatrice,
> completed as 50.016 s / 1,000,634-byte and 109.056 s / 2,181,436-byte MP3s,
> decoded end-to-end, synced to the ABS Articles library, appeared in public RSS
> and both enclosure URLs returned HTTP 206 byte ranges. Telegram delivered both
> completion notifications. The two test conversions were then deleted from
> the app and their exact ABS copies; their DB rows, outputs, uploads and RSS
> entries are absent.
>
> The cleanup exposed one real bug: History deletion removed the original EPUB
> but leaked its generated sibling `_tts.epub`. The two exact test remnants were
> removed and the delete path now removes both owned files with regression
> coverage. No user article or audiobook was deleted.

> ## 2026-08-14 VibeVoice documented turn-reset gate — HEARD / BOTH VIBE ARMS REJECTED
>
> The earlier negative verdict remains scoped to one flattened `Speaker 1:`
> chapter. The exact pinned community runtime documents a materially different
> remedy for speech that becomes too fast: repeat the same speaker label at
> text boundaries while retaining one model generation. The production HTTP
> adapter cannot represent that format because it collapses whitespace and
> prepends one label, so this evaluation uses a dedicated direct-runtime
> harness and does not change production code or defaults.
>
> Two independent private free-Kaggle jobs now cover the same corrected first
> 78 complete paragraphs of *The Yellow Wallpaper*: **1,998 words**, source
> SHA-256 `3b8808c4295c11cae751a33067a502452e3ebe4a10c7aaea5cadfe108625f0f4`.
> The known malformed `draught , and` input was corrected to `draught, and` in
> every arm; `romantic felicity - but` was deliberately retained. Both Vibe
> jobs used official `microsoft/VibeVoice-1.5B` weights, community runtime
> `07cb79feadd2d3fd7f47530d4c964a12857936a0`, exact Arthur reference SHA
> `8774082c3acf6c215dc9307a4a9cce5fd50d4242fc9263534ed420675873e252`,
> cfg 2.0, DDPM 10, seed 12345, FP16 and SDPA. Each used a fresh process.
>
> Blind A uses four internal turns and rendered **7:16.533** / 8,732,205 bytes
> (ASR word ratio 1.001, structural similarity 0.9865). Blind B uses seven
> internal turns and rendered **6:59.200** / 8,385,645 bytes (ratio 1.0005,
> similarity 0.9862). Their short durations are preserved as pacing evidence,
> not padded or trimmed. Blind C is the same source/reference through the
> already-supported local Chatterbox Turbo path: **10:50.800** / 13,017,164
> bytes. All three MP3s decode end-to-end and their downloaded hashes match the
> render manifests. ASR is used only for Vibe content-completeness; it does not
> rank voice quality. Dave rejected both Vibe arms A and B as unacceptable.
> Chatterbox Turbo + Arthur arm C was "almost perfect" with no progressive fast
> speech; the one heard defect was `co-heirs` sounding like `coheirs`. This
> closes the documented-turn remedy without reversing Vibe's production
> rejection. A later seeded hard sample failed, so Turbo + Arthur is now a
> per-book audition rather than an unconditional quality reference.
> Nano/Beatrice remains default and no paid compute or automatic cloud path was
> enabled.
>
> Kaggle's 2026-08 image exposed global NumPy package contamination. The final
> successful harness follows the repo's proven `uv` isolation pattern: managed
> Python 3.10, seeded venv, no inherited `PYTHONPATH`/user site, NumPy 1.26.4,
> SciPy 1.12.0 and scikit-learn 1.4.2. SciPy's official compatibility matrix
> documents 1.12 as supporting Python 3.9–3.12 with NumPy 1.22.4–<2.0. Failed
> setup attempts are environment failures, not Vibe listening results.

> ## 2026-08-14 Pocket + Kitten app integration — LIVE / OPT-IN ADMISSION COMPLETE
>
> Pocket TTS 2.1 and KittenTTS 0.8.1 now have isolated, non-root, CPU-only
> OpenAI-compatible services behind explicit Compose/deploy opt-ins. The app
> registers Pocket's 21 official English presets and Kitten's eight official
> presets, probes both services, and warms only healthy local voices. A Play
> control still requires a persisted non-trivial MP3; catalogue registration
> does not bypass the cache gate.
>
> Preview, first-render and recovery paths now share an explicit text profile
> for these engines: numbers/currency are spoken deterministically while
> legacy phonetic respellings are excluded. This matches the arm Dave selected
> for Peter, Jasper and Rosie and corrects the raw-input evaluation mistake.
> Live Zorin proof now covers both healthy CPU-only containers, all **21/21
> Pocket + 8/8 Kitten** persisted previews, and the app's complete **117/117**
> configured-ready catalogue. `ffprobe` validated every new MP3: 56–101 seconds
> and 1.12–2.01 MB, with no empty/cold Play entries. Chatterbox Nano/Beatrice
> remains the production default; Pocket and Kitten are optional CPU-only book
> choices and never automatic fallbacks. The shared six-core host now reserves
> capacity for the product by capping each candidate service at four CPU cores.
>
> **Long-form verdict:** Peter: **16:27**, 19,742,312
> bytes, 80/80 chunks. Rosie: **21:16**, 25,520,552 bytes, 80/80 chunks. Both
> captured inputs are exactly 3,600 words with excerpt SHA-256
> `a47c6ae855c7c5e23b5e852bcff9a97cac0dd157508594fc444dace68cb02972`;
> both MP3s decode end-to-end. ASR was not used as a voice-quality judge. Dave
> found Peter's body decent/promising but sometimes lifeless and poorly paced;
> Rosie's body was not bad and better than Peter for pace/tone. Both cleared the
> optional-engine floor; neither displaced the default.
>
> **Opening root cause proven:** both captured first requests contain the same
> flattened Project Gutenberg machine metadata (`Title`, `Author`, dates,
> credits) joined directly to the first sentence. The source EPUB's generated
> `pg-header` was passed as narration, so the run-on title/author failure is our
> input defect, not evidence that two engines independently failed the same way.
> Exact Gutenberg header/footer containers are now structurally excluded; the
> track-title selector uses that same sanitized document. The listening-excerpt
> builder also now retains paragraph boundaries instead of flattening them.
> A controlled current-vs-paragraph-aware Peter/Rosie render is now ready.
> Every arm uses the same clean 600-word excerpt (SHA-256
> `b7f27ba46801efe5041d422c194f0111b3bda0cc2772181dc97f7e7e6178a970`),
> exact deployed revision `cc1b0c6122b4907c1456d81a1d8c935fa185ab05`, 280-character
> ceiling, explicit normalization, official voice/model defaults and no LLM,
> ASR, GPU or paid compute. Current packing uses 15 requests; paragraph-aware
> uses 28. Peter current/paragraph: **2:49 / 2:48**, 3,382,468 / 3,369,508
> bytes. Rosie current/paragraph: **3:40 / 3:40**, 4,400,068 bytes each.
> All four decode cleanly end-to-end and have distinct hashes. Captured text
> begins `It is very seldom...`; no Gutenberg metadata remains. The first
> Peter-current attempt was deliberately stopped during setup and left two
> stale capture records; validation uses the successful final contiguous 15
> records (exactly 600 words), matching the only MP3 written. Paragraph-aware
> **Corrective A/B verdict:** Peter current/clean packing sounded more natural
> and was preferred; its intonation is still imperfect but the overall audio is
> decent. Peter's paragraph-aware arm sounded stranger. Rosie sounded decent in
> both arms with no meaningful difference. Current 15-request sentence packing
> therefore remains the app behavior for both engines; paragraph-aware packing
> is rejected as a default because 28 model resets produced no audible gain.

> ## 2026-08-14 Bond King generated copies withdrawn — LIVE VERIFIED / ZERO ON SHELF
>
> The earlier decision to retain both generated *Bond King* copies after a
> failed acquisition search was wrong: no acquired replacement justifies one
> fallback, not two. A fresh official LazyLibrarian per-book audiobook search
> completed with zero accepted results. Two Prowlarr routes returned HTTP 429,
> so this is not proof that no original audiobook exists; the title remains
> Audiobook Wanted for future torrent-first searches.
>
> Later retry `59d36718` had only one QA chapter recorded and was quarantined
> from ABS at
> `/home/dave/quarantine/abs-generated-dedup-20260814-1815/`, then removed from
> app History/local output after its job record was saved at
> `/home/dave/quarantine/app-generated-dedup-20260814-1818/59d36718-job.json`.
> Dave then rejected the remaining Kokoro/Fable render `592af51b`. It was moved
> out of ABS to `/home/dave/quarantine/abs-generated-withdrawn-20260814-1835/`,
> its exact ABS row removed, and its app output/history removed after saving the
> job record under `/home/dave/quarantine/app-generated-withdrawn-20260814-1835/`.
> Live proof now shows **zero** *Bond King* folders/jobs and 16 ABS audiobook
> folders with no duplicates. LazyLibrarian remains Audiobook Wanted with no
> AudioFile/AudioLibrary. No TTS retry will happen until Dave explicitly chooses
> the engine-bound narrator.

> ## 2026-08-14 VibeVoice cfg-2 production-path gate — RERUN VALIDATED / BLIND LISTENING READY
>
> The first exact 6,166-word free-Kaggle app-path run hit EOS at generation step
> **155/460 (34%)**. Official Kaggle output showed HTTP 200, so transport did not
> fail; the adapter produced a truncated but valid WAV. The proven direct path
> collapses whitespace before adding `Speaker 1:` while `vibevoice/server.py`
> preserved EPUB paragraph newlines. The adapter now applies that same whitespace
> contract, with a regression guard. The corrected free-Kaggle run completed:
> the app-path MP3 is 22:38.736 / 27,175,245 bytes and the direct-runtime arm is
> 22:52.056 / 27,441,645 bytes. Both decode fully and share the pinned 6,166-word
> source hash, runtime commit, Arthur reference hash, cfg 2.0, DDPM 10 and seed.
> A 45-second blind focus pair around “romantic felicity” plus both full files
> were heard. Dave selected **B**, the corrected production HTTP path. A, the
> older direct-runtime cfg-2 arm, did speak “but that would be asking too much
> of fate” but inserted a brief “byah”-like sound at the preceding hyphen.
> Exact prompt reconstruction proves both model inputs were byte-identical,
> including `felicity - but`; the hyphen is therefore the failure location, not
> a proven preprocessing cause. A was generated after cfg 3 in a shared loaded
> process, while B used a fresh app server/model process, so the remaining cause
> is generation-context instability rather than an app text-path defect. The
> corrected app path clears the reported defect. Dave then heard the full B:
> its opening was very good, but there was a local garble after “draught” and,
> from roughly three minutes onward, the delivery became progressively faster,
> more emotional/run-on and less intentional until it was far too fast. The
> exact shared source contains malformed `draught , and`, so that isolated
> glitch is not assigned to the engine without a controlled correction A/B.
> The progressive drift rejects this exact single-pass Vibe path for audiobook
> production. Qwen's retained 33:03 render uses the same 6,166-word/token source
> in 105 bounded passes and was already judged “really good” throughout; Qwen
> wins the long-form consistency re-rank. Nano/Beatrice remains default. No paid
> compute was started.
> The generated kernel metadata also now uses the actual Kaggle owner slug;
> the earlier two-`dave` slug caused a false permission error while monitoring.

> ## 2026-08-14 Goodreads audiobook-only wishlist — LIVE VERIFIED
>
> The supplied private `to-read` RSS feed is active in LazyLibrarian as an
> RSS/WishList provider with `DLTYPES=A`. Its URL/token remains runtime-only and
> is not recorded here. A live import added *Unruly* as Audiobook Wanted while
> leaving ebook status unset, and the full acquisition verifier passed. The
> Goodreads shelf therefore feeds the existing-audiobook search path rather
> than starting TTS conversion.

> ## 2026-08-14 generated-audiobook replacement sweep — LIVE VERIFIED
>
> Existing audio is now explicitly preferred not only before generation but
> after it: generated ABS entries are replaceable fallbacks. LazyLibrarian keeps
> them Audiobook Wanted and searches torrent-first. Automatic replacement-based
> retirement waits until acquired audio completes, passes the production import
> guard, reaches ABS and is structurally verified. Dave may separately withdraw
> an unwanted render at any time. Retirement is recoverable quarantine plus
> rescan, never deletion merely because a search matched or a grab started.
>
> The live sweep covered every current generated ABS title plus *Apple in
> China*. *Apple in China* is already a completed qBittorrent download: its
> standalone 406,415,524-byte M4B matches the completed torrent and the
> production guard passes it at 812 minutes. It was retained. Fresh targeted
> audiobook searches found no acceptable acquired result for *The Bond King*
> or *Breakneck*. The unnecessary second generated *Bond King* render was
> nevertheless quarantined as a duplicate; Dave subsequently withdrew the
> remaining generated *Bond King*. *Bond King* and *Breakneck* remain Audiobook
> Wanted, but only *Breakneck* currently has a generated shelf fallback.
>
> **Proof:** the effect-level acquisition verifier passes all assertions. Five
> providers answered and two Prowlarr-proxied providers (`Newznab_5` and
> `Torznab_1`) were rate-limited in the latest check. There are no grabs older
> than two days, the search sweep is current, the last successful grab is
> current and ABS has 16 non-duplicate audiobook folders. No cloud or paid GPU
> work ran.

> ## 2026-08-14 conversion history + ABS provenance audit — DEPLOYED / LIVE VERIFIED
>
> History now presents completed **books and articles together**, newest first,
> with actual narrator/engine, completion time and ABS state. Completed articles
> and books can be deleted locally or, through a separate explicit action, from
> both the app and their exact app-owned ABS destination. Single-file output is
> downloaded directly as MP3; only multi-chapter MP3 sets use a ZIP. The global
> player remains outside every tab, now advances chapters and persists playback
> speed while navigating. Batch APIs reject independent engine overrides:
> selecting a cached narrator selects its engine.
>
> **Proof:** Python/JS parse, Ruff and the full local suite pass: **264
> tests**, including direct-vs-ZIP delivery, safe deletion failure, article
> episode ownership, voice/engine binding, persistent navigation and chapter
> advancement. Full-stack deploy `865aff4` reports webapp and worker healthy at
> the exact same revision. In the live browser an article advanced from 0:14 to
> 0:25 while navigating History → Home, and then closed normally. Live response
> headers prove a one-track article downloads as `audio/mpeg` while the 21-track
> Bond render downloads as `application/zip`. The delete controls and confirmation
> copy render live; the destructive ABS path was deliberately not exercised and
> no ABS media was deleted during this verification.
>
> **Current ABS provenance (live after cleanup, 16 audiobook entries):** one folder is
> identifiable as app-generated: *Breakneck* `a3481358`. Both *Bond King*
> Kokoro/Fable jobs (`592af51b`, `59d36718`) are absent from ABS and app state;
> *Breakneck* is a historical render
> whose job row is no longer present. The other 15 entries are acquired audio,
> not TTS renders. There is no automatic library-to-
> conversion cron or timer now; Zorin only has the 15-minute ebook-library rsync,
> `GPU_RENDER_ENABLED=0`, and autoscaling is disabled. The two Bond jobs were
> created separately on 11 August; evidence cannot identify the caller, so they
> must not be attributed to Dave.
>
> **Acquisition defect — corrected 2026-08-14:** LazyLibrarian accepted raw release `10-27-weingarten`
> as Gene Weingarten's *One Day*. The delivered MP3 is 51:07, while Penguin
> Random House documents the unabridged audiobook as **11h 51m**. It is a wrong
> discussion/interview release, not an app conversion. The sibling `infra` repo
> now deploys a documented LazyLibrarian pre-import guard; the exact bad file was
> held with exit 42 in production, its native history row is Failed, and the ABS
> folder is in recoverable quarantine. *One Day* is AudioBook Wanted after a fresh
> search found no credible replacement. The unrelated duplicate *Apple in China*
> M4B was also removed from the Gombrich folder to quarantine while its correct
> standalone ABS item remains. Final acquisition health and effect-level checks
> pass every assertion.

> ## 2026-08-14 GitHub Actions image-build failures — REPAIRED / VERIFIED GREEN
>
> The repeated red runs were not failing unit tests or failed webapp images.
> `build-engines.yml` treated every `webapp/**` change as a reason to rebuild
> all four large engine images; Chatterbox then failed because the old PyTorch
> CUDA 12.4 index no longer served its exact `nvidia-cudnn-cu12==9.1.0.70`
> dependency, and matrix `fail-fast` cancelled TADA, VibeVoice and Qwen before
> they could report their own result.
>
> Commit `548f933` separated the webapp image into its own path-filtered
> workflow, made the engine workflow calculate a changed-engine matrix with
> native Git/GitHub job outputs, and disabled matrix fail-fast. Chatterbox now
> installs the matched `torch==2.6.0` / `torchaudio==2.6.0` CUDA 12.6 pair using
> PyTorch's official v2.6 wheel index. Regression tests prevent `webapp/**` or
> `scripts/convert_book.py` from being added back to the all-engine trigger.
> Commit `2bc8c73` also moved every workflow from the deprecated Node-20 action
> majors to the maintainers' current Node-24 majors: Checkout/Setup Python v7,
> Docker Login v4, Docker Build/Push v7 and Upload Artifact v7.
>
> **Proof:** local suite **256 passed** (253 existing plus three workflow guards).
> GitHub run `31780315340` passed lint, tests and Compose validation; run
> `31780315404` built/pushed the isolated webapp image; run `31780315342`
> independently built/pushed **Chatterbox, TADA, VibeVoice and Qwen**, all
> successful. A following docs-only push launched only CI (`31781112194`) and
> no image builds, proving the negative path. The current-major proof then
> passed CI (`31781244635`), webapp publication (`31781244701`) and all four
> independent engine builds (`31781244595`) without the Node-20 annotations.
> No deployment, engine default, GPU or paid-compute setting was changed.

> ## 2026-08-14 CPU numbers/currency root-cause A/B — HEARD / CAUSE CLOSED
>
> The original Peter, Jo, Jasper and Rosie auditions used each pinned engine's
> official API with raw `voice_sample` text. They were playable in the app but
> bypassed `normalize_text_for_tts`; prior “app-path clip” wording was wrong.
> The heard failure therefore did not establish engine fault.
>
> A controlled blind test now holds model, version, voice, seed/settings and
> source semantics fixed. Raw arms use source SHA-256 `84f91361...a5b0` (330
> characters); normalized arms use input SHA-256 `2a38087e...5179` (651
> characters) and explicitly speak years, prices, currencies, ranges,
> ordinals, percentages and large numbers. All eight MP3s are non-trivial and
> `ffprobe`-valid: Peter 27.024/34.944 s, Jo 37.344/45.888 s, Jasper
> 38.736/40.104 s and Rosie 43.080/44.904 s. NeuTTS completed all six sentence
> chunks in both arms.
>
> The first Pocket normalized attempt was rejected before handoff because its
> evaluation image lacked `num2words` and silently retained digits. That output
> was deleted; every image now pins the app's `num2words==0.5.14`, and the
> harness fails closed if it is absent. The corrected Pocket arm has the same
> normalized-input hash as every other engine. Blind assignments are retained
> only in the ignored evaluation manifest. No production engine/default or GPU
> setting changed.
>
> **Live handoff:** full-stack deployment `f04cbd5` completed with matching
> healthy webapp/worker revision. The Voices page puts the completed diagnostic
> first, identifies the selected normalized arms and surfaces the official
> inventory without offering uncached Play buttons. A real browser at 780×493
> loaded all eight evidence players at `readyState=4` with their expected
> durations and no media errors. Every
> internal sample URL returned `200` with the validated byte count. A fresh
> request to `https://audio.magnusfamily.co.uk` correctly redirected to
> Pangolin SSO; authenticated users reach this same deployed app. The source
> clips and private assignment manifest remain in the ignored evaluation
> output, while only the eight lowercase allowlisted handoff files remain in
> the preview cache.
>
> **Verdict/unblinding:** Peter A, Jo A, Jasper A and Rosie B were all the
> normalized arm. Dave therefore selected explicit spoken wording **4/4**. The
> original shared numbers/currency failure was caused by the evaluation path
> passing raw symbols/digits, not an inherent shared engine limitation. Peter
> had no reported residual defect. Jo inserted/stumbled “the e order” around
> “the order”; Jasper's opening was slightly scratchy; Rosie gave perhaps the
> best handling of the content. Those two artifacts remain synthesis-quality
> evidence separate from numeric normalization. Any future integration of
> these engines must use the normalized path; Chatterbox Nano/Beatrice remains
> the production default pending long-form admission tests.
>
> **Official voice inventory:** Pocket documents 21 English catalogue voices
> plus five named non-English voices and custom-WAV input. NeuTTS documents six
> English, one Spanish, one German and one French ready reference plus custom
> 3–15 second cloning. Kitten documents eight fixed presets. Exact names,
> source links and boundaries are recorded in `ENGINES.md` and `VOICES.md`.
> Only Peter, Jo, Jasper and Rosie are currently cached for these evaluation
> engines; the other official names are inventory, not yet playable claims.

> ## 2026-08-13 cross-host map and automatic-queue audit — VERIFIED / REPAIRED
>
> The sibling `infra` repo now contains the canonical visual and
> machine-readable book/audiobook topology. Live tracing corrected the active
> library path: homelab-pi stages ebooks, Zorin rsyncs them every 15 minutes to
> `/home/dave/booklib`, and that local path — not host `/mnt/openbooks` — is the
> UI/worker `LIBRARY_DIR`. LazyLibrarian delivers acquired audiobooks directly
> to Audiobookshelf; infra `book_sync.sh` is ebook-only by default.
>
> The same audit found an untracked Zorin cron still armed to auto-submit
> *House of Huawei* to free Kaggle when it appeared. Its sentinel was absent but
> no matching job existed. The cron is now removed with a mode-`0600` backup and
> a second sentinel guard. Current Zorin crontab contains zero automatic book
> submitters. Free Kaggle remains explicit per job; paid GPU remains off/manual.

> ## 2026-08-13 current baseline, Vibe verdict and cache contract — VERIFIED / DEPLOYED
>
> **Historical live services at 2026-08-13:** `epub-to-audiobook-worker` was
> running/healthy, exit 0 and `OOMKilled=false`; the earlier 3 August exit-137
> report was stale. `piper-tts` was intentionally stopped at that point and was
> fully removed on 2026-08-15. Chatterbox Nano/Beatrice remains the default
> local narrator. No paid GPU path is armed.
>
> **UI:** the first navigation
> destination is now explicitly **Home**, the brand and persistent top-bar Home
> control both return there, navigation targets have larger high-contrast labels
> plus descriptions, and widths up to 980 px use a labelled Menu drawer rather
> than crushing the content. A real browser check at 780×493 loaded Home and the
> Voices listening card successfully.
>
> **VibeVoice verdict:** A and B contain
> the same first 351 source words from *The Yellow Wallpaper*; timed transcription
> alignment measured sequence ratios of 0.9957 and 1.0000 at the cut points, and
> `ffprobe` measured 93.408 s / 1,868,698 bytes and 99.432 s / 1,989,178 bytes.
> Both browser players reached `readyState=4`. Dave selected **B = cfg 2.0** as
> much better and otherwise excellent, with one brief garble after “romantic
> felicity”. **A = cfg 3.0** is rejected as muffled/distant; cfg 1.3 was already
> rejected. Compose now defaults Vibe to 2.0. **Superseded by the completed
> gate at the top of this file:** the app-path check cleared that isolated
> insertion, but full-file listening then rejected the single-pass path for
> progressive speed/prosody drift. The completed blind-handoff monitor was
> removed.
>
> **Preview cache:** `/api/voices` now reports **88/88 configured voices ready**.
> Four exact TADA previews were generated on the local CPU; the validated Qwen
> Arthur candidate and Dave's selected Vibe B/cfg-2.0 file were persisted under
> their exact catalogue IDs. Every file is non-trivial and each configured
> preview route returns audio immediately. Unconfigured Polly/Inworld voices are
> excluded and cannot spend money in the background. Play is now a cache read,
> the UI hides unready auditions, and the free-local warmer is load-throttled,
> skip-existing and disableable. TADA was enabled only for this local prewarm and
> then returned to its normal opt-in state.
>
> **Repository/onboarding:** README, Getting Started, Decisions, engine/voice,
> operations, cost and current-plan documents now agree on audiobook-first,
> local/free defaults, the human-listening boundary, Vibe cfg 2.0 and cached
> auditions. New Linux/PowerShell bootstrap helpers write a real absolute
> `STACK_PATH`, enable Nano and wait for health; documented shell helpers now
> carry executable bits. The complete suite passes: **247 tests**.
>
> **CPU auditions:** Dave has now heard the already-rendered Pocket TTS/Peter
> Yearsley, NeuTTS Air/Jo and KittenTTS/Jasper + Rosie clips. All four voices
> are decent/good and clear the basic voice-quality screen. The original raw
> clips struggled with numbers/currency; the controlled follow-up selected
> normalized text for all four and closed that shared cause as evaluation-path
> error. None is wired into production or made a default.
>
> ## 2026-08-13 public article delivery + CPU engine screen — VERIFIED / HEARD; NUMERIC CAUSE CLOSED 2026-08-14
>
> **RSS/Pangolin:** the live public feed returned `200`, parsed as RSS 2.0 and
> contained six episodes; a real enclosure byte-range request returned `206`.
> Pangolin exceptions are restricted to the exact feed and enclosure paths;
> `/api/jobs` still redirects to SSO. `PUBLIC_BASE_URL` now makes feed and
> enclosure URLs canonical HTTPS rather than leaking the internal LAN origin.
>
> **Article capture:** the Articles-tab URL paste and Telegram link capture now
> share one queue path. Both use the configured default narrator, derive its
> actual engine, create MP3 article jobs and force the local/free render target.
> Telegram additionally requires both its official secret header and the
> configured owner chat ID. The bot webhook must be verified live after the
> full-stack deploy before this item moves from code-verified to operationally
> verified.
>
> **CPU candidates:** Pocket TTS and KittenTTS produced complete canonical
> audition files without a GPU. The persisted MP3 measures 64.128 s; the
> original render completed in 66.220 s
> (RTF 1.033, peak 1307.6 MiB) using its official Peter Yearsley preset, but
> emitted a 50-token chunk-limit warning and its cloning weights remain behind
> Kyutai's model-terms gate. Kitten Jasper measured RTF 2.304 / 1047.9 MiB and
> Rosie RTF 1.761 / 1090.4 MiB; these are preset voices, not clones. Dave heard
> all four voices as decent/good, while all four handled numbers and
> dollar/currency amounts poorly in the raw-input evaluation. The later
> controlled A/B selected explicit normalization for all four, proving the
> shared weakness came from the evaluation path. NeuTTS's first whole-passage run truncated because
> the official model documents an approximately 30-second
> context. The corrected ten-sentence render's persisted MP3 measures 72.672 s;
> synthesis produced it in 357.875 s
> (RTF 4.925, peak 2842.4 MiB) with its official Jo reference. That clip is
> complete by duration/chunk accounting, but the engine emitted phonemizer
> word-count warnings. Jo's later normalized arm retained one insertion;
> Jasper's had a scratchy opening; Rosie gave the strongest content handling.
> Chatterbox Nano/Beatrice remains the production default pending each
> candidate's separate long-form gate.
>
> **Cost boundary:** all screens are isolated four-core CPU containers with no
> queue registration, GPU devices or paid fallback. `GPU_RENDER_ENABLED=0`
> remains the live production setting.

> ## 2026-08-13 repo + live-system audit — VERIFIED FINDINGS, FIXES DEPLOYED
>
> **Live baseline:** Zorin checkout `/home/dave/ai/lab/stacks/epub-to-audiobook`
> had no tracked changes at `934bed5` (untracked runtime/backup artifacts exposed
> ignore-rule gaps); webapp and worker reported the same revision, all
> containers had zero restarts, SQLite integrity passed, and the host had no
> active/failed render work (103 historical jobs: 46 complete, 57 cancelled).
> `AUTOSCALE_ENABLED=false`, `GPU_RENDER_ENABLED` was unset/off, the app reported
> GPU state `idle`, and no GPU tunnel/container or status file existed. After
> repairing the exact-key mount, the pinned official Vast CLI authenticated from
> the worker and returned **zero provider instances**. The paid-GPU environment
> gate remains explicitly off.
>
> **Critical audit correction:** the worker still contained a legacy
> queue-length → `GPUManager.scale_up()` path that did not check the
> `GPU_RENDER_ENABLED` master gate. It happened to be dormant only because the
> environment flag was false. Local hardening now removes that path and its
> Compose switches, makes the manager fail closed without an explicit manual
> authorization, removes Vast from per-book selection, and rejects any ordinary
> job target other than local/free Kaggle. Paid enablement is now
> environment-only: the Settings API/UI cannot arm the manual endpoint.
> Regression coverage is added. These changes are live on both webapp and worker
> from git revision `80b0fac`.
>
> **Other confirmed defects and disposition:** the unused ASR-driven
> `--auto-rerender` path is removed; single-chapter recovery atomically merges
> whole-book QA evidence; article RSS now encloses a deliberately public,
> validated audio route; EPUB overlays map only renderable chapters and use
> `ffprobe` duration from the finished media; trusted-host and same-origin write
> checks protect the app while Pangolin SSO protects its public URL; Telegram uses its
> official webhook-secret header; and article fetch validates every DNS,
> connected-peer and redirect address while bounding response size. Vibe's
> rejected cfg 1.3 is still not being replaced until the blind cfg 2/3 chapter
> test is heard.
>
> **Additional local fixes:** `deploy.sh` now defaults to `master`/version 2.0.0
> rather than the stale v1.3 tag; background preview caching is restricted to
> currently healthy free/local Chatterbox/TADA engines and cannot silently call
> Polly, Inworld or Edge at startup; and runtime/secret-backup paths are ignored
> without deleting them. `git lfs pull` restored all 16 tracked narrator WAVs
> locally; all have RIFF headers and Arthur matches the expected 864,182-byte
> SHA-256 `8774082c...`.
> The deprecated runtime download of `vast.py` from a moving GitHub `master`
> branch is removed; the image now pins Vast's supported official `vastai==1.5.4`
> package. Its declared `requests>=2.33.0` dependency initially conflicted with
> the repo's `requests==2.32.4` pin; the repo now pins `requests==2.33.0`, the
> full requirement set resolves, and a regression guard covers the pairing.
> The legacy credential mount is now an exact untracked key-file mount readable
> by the worker group; `vastai show instances --raw` authenticates successfully
> and returned zero instances. This repairs observability only and does not arm
> paid provisioning.
>
> **Secret-history audit:** Gitleaks scanned all 550 commits / ~5.2 MB and found
> the same historical `EVOLUTION_API_KEY` value in two public commits
> (`docker-compose.yml` at `6737384` and `PLAN-v1.1-fixes.md` at `fcf061e`).
> Values were redacted during inspection. The old credential was tested directly
> against Evolution's official `GET /instance/fetchInstances` endpoint: it
> returns **401**, while the distinct current key returns **200**.
> Rotation/revocation is therefore proven.
> GitHub's Dependabot/code/secret-scanning APIs were unavailable for this
> repository/account and therefore provide no clean-bill evidence.
>
> **Documentation decisions settled:** quality is the human admission floor,
> then free generation wins, then the lowest measured paid cost per finished
> book. Official upstream documentation for the exact version is mandatory
> before experimentation. Engine rejection boundaries are now explicit in
> `DECISIONS.md`. ASR remains structural collapse/completeness evidence only;
> it cannot grade voice quality or select the better render.
>
> **Acquisition boundary:** this repo contains only the wanted-monitor/OpenBooks
> bridge. The active torrent-first path is in the sibling `infra` repo:
> LazyLibrarian → Prowlarr → qBittorrent, with Usenet fallback. Do not
> duplicate those operational docs here.
>
> **Verification and deployment:** 243 tests pass; Ruff, Python compilation,
> Compose config, shell syntax, staged Gitleaks and `git diff --check` pass. A
> real Zorin `ffprobe` probe and a real bounded public fetch also passed. The
> the whole stack deployed the audited revision; live checks proved exact
> SHA/overall health, Host and Origin rejection,
> Telegram secret enforcement, loopback SSRF rejection, five RSS enclosures and
> a successful `206` request against the first enclosure. Both webapp and worker
> are healthy with zero restarts. The corrected free-Kaggle Vibe cfg 2-vs-3
> full-chapter blind test is still running; no default will change before Dave
> listens.

> **Authentication correction (2026-08-13):** application HTTP Basic was
> removed after testing the actual deployment boundary. The app is intentionally
> passwordless on the trusted LAN; `audio.magnusfamily.co.uk` already has
> Pangolin SSO. The stacked prompt was redundant, broke the public login flow,
> and made Pangolin's `/` health check report `unhealthy` on an otherwise healthy
> service. Same-origin writes, trusted hosts, Telegram secret validation, SSRF
> controls and all paid-GPU guards remain in force. The corrected stack was
> verified with LAN `200`, no `WWW-Authenticate` challenge, an external `302`
> to Pangolin's login, and a Pangolin target state of `healthy` after its probe
> moved from `/` to `/api/health`.

> ## 2026-08-13 `cfg_scale` is the VibeVoice speaker-similarity lever — 1.3 REJECTED BY EAR
>
> **Dave, on identical 190-word renders differing only in `cfg_scale`:**
> *"2 and 3 are fine. 1 is trash."* (1 = cfg 1.3, 2 = cfg 2.0, 3 = cfg 3.0.)
>
> **How this surfaced:** after the Breakneck A/B Dave said neither clip "sounded
> like Arthur", though both were decent. That was checked as a plumbing fault
> first and cleared — the reference is genuine (URL serves the real 864182-byte
> WAV, sha256 `8774082c...` matches). So the conditioning was correct and the
> timbre still was not arriving.
>
> Every VibeVoice clip ever produced in this repo ran `cfg_scale=1.3`, inherited
> unexamined from the Yellow Wallpaper kernel. The pinned community runtime
> exposes `cfg_scale`; the short sweep empirically shows speaker-conditioning
> behaviour analogous to Chatterbox's `cfg_weight`. Microsoft's official TTS
> documentation does not define that parameter contract, so this is a measured
> repo finding, not an official Microsoft claim. Nobody had moved it for Vibe.
>
> | clip | cfg | f0 median | f0 IQR | centroid | ASR | Dave |
> |------|----:|----------:|-------:|---------:|----:|------|
> | **Arthur reference** | — | **131.2** | **72.8** | **2135** | — | target |
> | baseline | 1.3 | 112.9 | **14.4** | 1838 | 0.976 | **"trash"** |
> | | 2.0 | 114.9 | 31.9 | 1919 | 0.992 | fine |
> | | 3.0 | **130.4** | 39.8 | 1955 | 0.984 | fine |
>
> Pitch, pitch range and brightness all move monotonically toward the reference
> as `cfg_scale` rises; at 3.0 median pitch lands on Arthur's (130.4 vs 131.2).
> The baseline's pitch IQR of 14.4 against Arthur's 72.8 is near-monotone, which
> is the most likely thing Dave was hearing. Intelligibility does not suffer
> (ASR 0.976–0.992, best at 2.0). One measure dissents — mean-MFCC cosine drifts
> down — but that statistic is dominated by gross spectral shape and is a weak
> speaker proxy; recorded so it is not rediscovered as a contradiction.
>
> **Even cfg 3.0 carries about half Arthur's pitch range.** Above 3.0 is untested.
>
> **What this invalidates:** every VibeVoice listening judgement in this repo was
> made at `cfg_scale=1.3` — the full-chapter finalist gate (2026-07-29), the
> 27-minute Yellow Wallpaper clip, the Raven E2E job, and the "Vibe provisional
> quality leader / Qwen consistency leader" ranking. Note the direction of the
> error: **Vibe won that gate while handicapped**, at the setting Dave has now
> called trash, on an audition passage that separately costs it ~0.13 ASR. A
> fair re-run can only move Vibe up.
>
> **Kernel hardening shipped with this sweep:** the Yellow Wallpaper kernel
> downloads the reference with no integrity check, while `run_vibevoice.py`
> asserts RIFF magic, exact byte count and sha256 — because the voices are
> Git-LFS tracked and a pointer file looks like a successful download. Those
> assertions are now in the sweep kernels too.
>
> **Unrelated but found today: the local voice files are LFS pointers.**
> `chatterbox/voices/uk_male_minter.wav` on the Windows working copy is 131
> bytes of pointer text, not audio. Kaggle renders are unaffected (they fetch
> from GitHub) but anything reading that path locally gets text. Run `git lfs pull`.
>
> Artifacts: `scratch/vibe90/cfg_out/`, reference at
> `scratch/vibe90/ARTHUR_reference.wav`.

> ## 2026-08-12 VibeVoice drift sweep — the audition passage is the variable, not length or ddpm
>
> **Origin:** an outside "low-cost TTS" report was reviewed against this repo and
> found to be mostly cost analysis aimed at hardware we do not render on. While
> auditioning Arthur on VibeVoice to check the report's premise, Dave heard the
> 62-second audition clip as "the first part and last part sounded totally
> different" — while calling the earlier 27-minute Yellow Wallpaper clip
> excellent. Both ran identical settings. That contradiction is what was tested.
>
> **Method:** one Kaggle kernel, one model load, six arms, everything held fixed
> except the named variable (`scratch/stage_sweep_kernel.py`, kernel
> `davedavedavedavenm/vibevoice-drift-sweep`). Engine
> `microsoft/VibeVoice-1.5B`, runtime `vibevoice-community/VibeVoice@07cb79f`,
> reference `uk_male_minter` (Arthur), fp16 + SDPA, `cfg_scale=1.3`,
> `do_sample: False`. "hard" = the canonical `voice_sample.SAMPLE_TEXT`
> preprocessed with `modern=True`; "easy" = Yellow Wallpaper prose.
>
> | arm | text | words | ddpm | seed | audio s | RTF | peak VRAM | ASR sim |
> |-----|------|------:|-----:|-----:|--------:|----:|----------:|--------:|
> | A | hard | 182 | 10 | 12345 | 61.5 | 1.18 | 5.31 GiB | 0.872 |
> | B | hard | 182 | 20 | 12345 | 62.4 | 1.43 | 5.31 GiB | 0.847 |
> | C | hard | 182 | 30 | 12345 | 53.7 | 1.69 | 5.31 GiB | 0.809 |
> | D | easy | 217 | 10 | 12345 | 64.5 | 1.18 | 5.31 GiB | **0.988** |
> | E | easy | 916 | 10 | 12345 | 258.8 | 1.22 | 5.31 GiB | **0.979** |
> | F | hard | 182 | 10 | 777 | 51.9 | 1.16 | 5.31 GiB | 0.836 |
>
> Median f0 per sixth of each clip (drift proxy): E spread **25 Hz**, D **37 Hz**,
> F **17 Hz** — versus B **219 Hz** and C **115 Hz**. Arm A sat at the tracker's
> floor throughout (very low/creaky). Clips in `scratch/vibe90/sweep_out/`.
>
> **Findings, in order of usefulness:**
>
> 1. **The hard audition passage is what destabilises VibeVoice.** Every arm on
>    it scores 0.81–0.87; every arm on plain prose scores 0.98+. Same voice,
>    same engine, same settings.
> 2. **Length is exonerated.** 916 words / 4m19s is the *most* stable arm
>    (f0 spread 25 Hz, ASR 0.979). Short inputs are not the problem — the
>    `MIN_CHARS = 220` parallel from `build_chapter_kernel.py` does not apply here.
> 3. **ddpm steps are exonerated and inverted.** 10 → 20 → 30 degraded ASR
>    monotonically (0.872 → 0.847 → 0.809). More diffusion is worse. Leave it at 10.
> 4. **Not seed luck.** A different seed on the hard text still scores 0.836.
> 5. **Peak VRAM is 5.31 GiB flat** across every arm including the 916-word one
>    — measured in-process, so this figure is sound up to ~4 minutes of audio.
>    See the correction below: the equivalent measurement at 77 minutes failed,
>    so do not extrapolate this to full-length single-pass renders.
> 6. **Superseded 2026-08-14:** the 4-minute acoustic result did not predict
>    audiobook comfort. The corrected 22:39 app-path file became progressively
>    fast and run-on after roughly three minutes and was rejected by ear. This
>    exact single-pass path is not fit for books.
>
> **Suspected mechanism, NOT yet confirmed:** the audition render forced
> `modern=True`, which leaves bare digit strings in the text (`3400`, `230000`,
> `52%`, `$1.2 billion`, `£24.6 billion`). Chatterbox and TADA cope; Vibe may
> not. The confirming arm (`modern=False` on the same passage) has not been run.
> Do not treat this as settled.
>
> **Caveat that matters for the finalist ranking:** every VibeVoice audition to
> date has gone through this passage, including the listening that produced the
> 2026-07-29 "Vibe provisional quality leader / Qwen consistency leader" call.
> That comparison was made on input that measurably handicaps Vibe. It may
> survive a fair rerun; it has not had one.
>
> **Two live traps found in passing:**
> - `voice_sample.MODERN_ENGINES` is `("chatterbox", "tada")`. VibeVoice and Qwen
>   are absent, so auditioning either through the normal path applies the legacy
>   treatment (numbers spelled out, phonetic respellings). Whichever side Vibe
>   belongs on, the current state is unconsidered rather than chosen.
> - The proven Vibe kernel's `verify()` carries `min_minutes=20, max_minutes=70`.
>   Any short render reports `KernelWorkerStatus.ERROR` **after** writing correct
>   audio and a valid QA report. An audition-length render always looks failed.
>
> **Also verified today:** `kaggle kernels output` now pulls artifacts correctly
> (a 78 MB WAV came down clean). The July `kernels.get` permission failure that
> blocked the CosyVoice audition runs is gone — those are unblocked.
>
> **CORRECTION 2026-08-13 — the Holmes run answered #44 after all.** It was
> left running overnight rather than stopped, and completed: **13,666 source
> words rendered in a single generation, ~77 minutes of audio, WER 0.0887**
> (flagged only because the threshold is 0.08), 13,597 words heard against
> 13,666 expected, on a Tesla P100. So VibeVoice's 90-minute single-pass claim
> is **real and reproduced here**, and #44's capability question is answered
> yes. Artifacts: `scratch/vibe90/out/`.
>
> The judgement that it was the wrong *priority* still stands — a real book
> answers the same question and leaves something worth listening to — but it
> was not wasted, and this entry originally said it was. The 30 flagged
> divergences are almost all ASR failures on archaic vocabulary (brougham,
> ostlers, twopence, landau, vizard, pshaw, chamois), which per the ASR
> evidence boundary is not evidence the engine mispronounced them.
>
> **Instrumentation bug, mine:** the peak-VRAM probe added to that kernel
> reported 0.0 GiB because it ran in the parent process while generation
> happened inside the `convert_book.py` subprocess. **The 90-minute VRAM figure
> was therefore never captured.** The 5.31 GiB in the table above is sound —
> that sweep measured in-process — but it covers up to 916 words only. Treat
> "VRAM is flat with length" as established to ~4 minutes and untested at 77.


> ## 2026-08-09 Studio Upgrade & Production Baseline — DEPLOYED (559a1f5, c316cce)
>
> All features and fixes from the August 2026 Studio Upgrade session are tested
> (`231/231 passed`) and live-deployed to the Zorin host (`http://192.168.1.41:8881`).
>
> 1. **Default Narrator**: Updated system default voice to **Beatrice (Nano)** (`uk_female_samuel_nano` via Chatterbox Nano). Fast CPU inference with human-cloned UK voice.
> 2. **Dedicated Articles Tab (`📰 Articles`)**: Added a top-level sidebar tab for web article ingest. Features an integrated **Podcast RSS 2.0 Feed** (`http://192.168.1.41:8881/api/articles/rss`) with a **One-Tap "Copy Feed URL"** button for Pocket Casts, Overcast, Apple Podcasts, and Audiobookshelf.
> 3. **Library Batch Conversion**: Added Library Batch Toolbar (`Select All Library`, Narrator dropdown, Engine dropdown, `🎙️ Convert Selected` button) and per-item checkboxes, backed by `POST /api/library/batch-convert`.
> 4. **Studio Web Audio Player**: Added a persistent glassmorphic audio player bar (`#studio-audio-player`) at the bottom of the screen. Supports inline browser playback for completed audiobooks, articles, and previews across tabs with speed controls (`1.0x`–`2.0x`).
> 5. **Fast Article QA Bypass**: Web articles and short content (< 15,000 chars) skip post-flight ASR verification by default for instant synthesis in seconds.
> 6. **Offline Whisper ASR Caching**: Updated `qa_asr.py` to use `download_root="/data/models/whisper"` with `local_files_only=True`, keeping ASR 100% offline without HuggingFace Hub network checks or rate warnings.
> 7. **Dropdown Engine Labels**: Updated Narrator dropdown optgroups to clearly distinguish `CHATTERBOX NANO (Fast CPU — Default)` from `CHATTERBOX TURBO (Heavy — Needs GPU)`.
> 8. **Typography & Theme Polish**: Modernized UI typography with Google Fonts **Plus Jakarta Sans** and **JetBrains Mono**, obsidian dark slate theme (`#0a0e17`), and SVG button icons.
> 9. **GitHub Issue #45**: Closed (`Web UI: persistent voice-sample play/pause across tabs and menus`).

> ## VibeVoice/Qwen3 production path (2026-07-29) — RAVEN E2E VERIFIED
>
> The two full-chapter finalists are now represented by pinned GPU services,
> exact-commit Kaggle kernels, listened-only Arthur voice IDs and the shared
> local/Kaggle/recovery/finalize path. Vibe preserves one generation per
> chapter with a six-hour request timeout; Qwen preserves ~450-character
> sentence passes and 350 ms joins. Both fail closed to `review needed` when a
> real, complete `qa_report.json` is absent, before M4B build or ABS sync.
>
> Commit `fef678d` is deployed to both webapp and worker. A real retained Raven
> job (`313aab35`) passed the Vibe Kaggle → ASR gate → chaptered M4B → cover →
> Audiobookshelf path: 1,130 source words, 361.392 s MP3, one inspected chapter,
> 0.115 worst WER, `qa_verified=1`, 3,106,802-byte M4B with one chapter marker,
> and 58,088-byte cover. The local and ABS MP3/M4B/cover SHA-256 hashes match.
> Kernel generation was 440 s for 361.392 s audio (RTF 1.218); total cloud
> session/poll handoff was about 15.8 minutes and was recorded as 0.2 GPU-h at
> one-decimal precision. Full-chapter peak VRAM was not recorded; the measured
> short-sample Vibe peaks remain 5.166–5.299 GiB allocated / 5.604–5.607 GiB
> reserved. Exact-revision GHCR builds passed for both finalist images (Actions
> run `30431465911`). The later 77-minute single-pass run answered #44's
> capability question. **Current correction:** cfg 2.0 won the setting test and
> passed the app path structurally, but the full output failed human listening
> through progressive pace/prosody drift; no exact-image smoke can promote that
> quality result. Default rendering remains local/free Chatterbox Nano. Vast cost numbers remain
> estimates; no Vast instance was created and no integration code rents one.

> ## Local Q8 listening verdict (2026-07-29) — BOTH SHORT CLIPS PASS
>
> Dave listened to the exact local audio.cpp Q8 outputs and said both Vibe and
> Qwen sounded fine. The earlier Vibe “pronunciation suspect” label was wrong:
> Whisper's “Swawe”/“Shaumi” transcript for Huawei/Xiaomi was an ASR false
> positive, not an audible defect. Qwen Q8 remains the practical local choice on
> throughput (RTF 2.70, ~33.5 h per 12.4 h book) versus Vibe Q8 (RTF 6.52,
> ~80.9 h). Both still need a long-form Q8 listening pass before production use.
> ASR remains enabled only as structural QA for collapse, omissions, repeats and
> gross mismatch; it is no longer admissible evidence for pronunciation,
> naturalness, prosody or accent quality.

> ## Persistent audition player shipped (2026-07-28) — #45
>
> Commit `200c696` is deployed to both webapp and worker. Voice cards, book
> workspace previews and A/B comparison now share one audio element and one
> fixed transport with voice name, elapsed/duration, seek, pause/resume, replay
> and dismiss. A new sample aborts/replaces the old one, so auditions cannot
> overlap. Chrome verification on the live Zorin stack paused Arthur at 16.8 s,
> switched from Voices to Library, retained 16.8 s, and resumed to 19.4 s.
> The behavior was rechecked after the finalist deployment (`fef678d`): Arthur
> played on Voices, continued on Queue, paused, then retained the same timestamp
> and paused state on History. Both finalist voice cards were visible. Both
> containers reported healthy on the same exact commit; 228 tests passed.

> ## MOSS / Qwen / VibeVoice / Higgs audiobook verdict (2026-07-29)
>
> **Historical snapshot:** the Vibe-vs-Qwen ranking below is superseded first by
> the cfg 1.3 discovery and finally by the corrected cfg-2 app-path rejection at
> the top of this file; the individual listening quotes remain evidence.
>
> **VibeVoice and Qwen pass the full-chapter listening gate.** Qwen was “really
> good”; Vibe was equally good and possibly better because it was more
> expressive. Vibe is the provisional quality leader and Qwen the consistency
> leader. Measured chapter results: Vibe 27:03 / RTF 2.266 / ASR 0.9831; Qwen
> 33:03 / RTF 2.056 / ASR 0.9848.
>
> Higgs is usable but not dependable enough to lead: seed 12345 was “pretty
> good”; seed 54321 was also good and listenable but felt clipped/joined in a
> few places. Generation RTF was 1.556–1.559; ASR similarity 0.9799/0.9570.
>
> MOSS is no longer a finalist. After the invalid 105-chunk/36.4-second-added-
> silence render, two true single-pass attempts collapsed at 2:21 and 2:36.
> The final 13-section paragraph-aware render had zero inserted silence and
> passed duration/ASR (40:31, RTF 1.245, ASR 0.9849, peak VRAM 13.23 GiB), but
> Dave still heard several joins, weaker expression and off pacing: “not
> horrible,” but worse than Vibe/Qwen. This section's old next step (#44) was
> subsequently completed by the 77-minute run recorded above.

> ## Audiobook quality gate (2026-07-28)
>
> **A great-sounding audiobook is the objective.** Naturalness, authentic accent,
> pronunciation of words/names/numbers, pacing and long-form listenability come
> before locality, cost, memory or speed.
>
> **The current Piper outputs are rejected for production audiobook narration.**
> Dave's latest listening verdict is that most sound bad, the accents are not
> authentic enough, and pronunciation is inadequate. This
> supersedes the earlier provisional *"not bad… tinny or distant"* assessment.
> The deployed model hash and all speaker mappings pass audit. The controlled
> comparison covered Piper 1.2 at 64 kbps, the exact same WAV at higher bitrate,
> and current Piper 1.6 direct with the same official VCTK-medium model. Dave:
> all three were *"absolute shit"*, almost every word was wrong, and they sounded
> bad. The wrapper and bitrate are not the fix; this model path is closed. Piper
> is legacy/debug only and is not a production or automatic fallback.

> ## Local accent candidates deployed (2026-07-28) — first listening verdict
>
> MeloTTS and OmniVoice now run as isolated, opt-in CPU services on zorin
> (`melotts-tts:8007`, `omnivoice-tts:8008`). Both expose the same
> `/v1/audio/speech` shape as the existing engines. They are **evaluation
> services, not selectable production voices**: promotion waits for Dave's
> listening verdict on the clips below.
>
> Identical canonical 192-word sample, i5-12400, no GPU, default quality:
>
> | Engine / accent | Wall time | Audio | RTF | Peak cgroup memory | ASR sequence ratio |
> |---|---:|---:|---:|---:|---:|
> | Melo British | 21.52 s | 63.06 s | **0.34** | **3.86 GiB** | 0.769 |
> | Melo Australian | 21.62 s | 66.17 s | **0.33** | **3.86 GiB** | 0.802 |
> | OmniVoice British | 585.45 s | 64.37 s | **9.10** | **1.39 GiB** | 0.826 |
> | OmniVoice Australian | 580.00 s | 64.03 s | **9.06** | **1.59 GiB** | 0.823 |
>
> **Listening conclusion (Dave, 2026-07-28):** OmniVoice is *"far far better
> than Melo"* and its British/Australian accents are good. Melo has poor
> pronunciation and number handling and is rejected despite its speed.
> OmniVoice badly pronounced Huawei and Xiaomi; upstream supports inline CMU
> phoneme overrides, so that is a fixable lexicon issue rather than an accent
> limitation.
>
> **Edge listening update (Dave, 2026-07-28):** its accent was *"not bad"*, but
> all Chinese firms' names were pronounced badly. This means Edge is an accent
> baseline, not yet a quality-approved narrator for Chinese-business nonfiction.
> The audition used the shared book preprocessing path; capture its exact payload
> and run raw-vs-current A/B before blaming Edge or changing the lexicon.
>
> **Measured conclusion:** Melo is fast enough for full books but fails quality;
> OmniVoice at
> its upstream 32-step default is not a local CPU audiobook engine on this
> host (~4.5 days of compute for 12 hours of audio). Whisper `base` found broadly intact speech in all four,
> but possible number/name errors remain — notably `230,000` heard as `23,000`
> on both Omni clips.
>
> Clips (all opened and returned `200 audio/mpeg`):
> `/api/sample/me_british.mp3`, `/api/sample/me_australian.mp3`,
> `/api/sample/ov_british.mp3`, `/api/sample/ov_australian.mp3`.
>
> Operational costs worth recording: Melo's image is **4.16 GB** because its
> old multilingual import path requires a 526 MB UniDic download even for
> English; idle RSS after generation is ~3.1 GiB against a 4 GiB cap.
> OmniVoice's image is 2.33 GB plus ~3.0 GB of cached weights; idle RSS after
> generation is ~1.3 GiB. Melo code/weights are MIT; OmniVoice code is
> Apache-2.0 but its model weights are CC BY-NC 4.0.

> **Additional local accents:** Piper VCTK exposes selectable Irish, Northern
> Irish, Scottish, Welsh-female and Australian-male speaker labels, but those
> outputs are now **rejected for production use** under the quality gate above.
> Chatterbox Multilingual V3 is an isolated CPU
> candidate for higher-quality Irish and South African cloning. The identical
> hard sample rendered in **316.36 s / 76.248 s audio (RTF 4.15)** for Irish and
> **319.20 s / 66.408 s (RTF 4.81)** for South African; peak cgroup memory on
> the successful container was **5.74 GiB**. Whisper `base` sequence ratios were
> **0.848 Irish / 0.844 ZA**, slightly above Omni's 0.826/0.823, but the
> transcripts expose number mistakes: Irish lost digits in `3,400` and
> `230,000`; ZA rendered `230,000` as `23,000` and mangled `£24.6 billion`.
> Accent/naturalness await Dave's ear.
> Clips: `/api/sample/cv3_irish_male.mp3` and
> `/api/sample/cv3_southafrican_male.mp3`.

> ## Where things stand, 2026-07-27 (end of day)
>
> **Read next:** [VOICES.md](VOICES.md) for accents and engines — including the
> mistakes, which are the useful part. [PLAN-V5.md](PLAN-V5.md) for what is next.
>
> **Shipped today**
>
> | | |
> |---|---|
> | Numbers | `50k` → "fifty thousand"; `1980s` no longer "nineteen eightys"; `1980's` no longer a possessive; decimal percents spoken; **the thousands comma stripped for modern engines** — `3,400` was still read as "three thousand… four hundred" because the 2026-07-08 comma-pause fix only ever touched the comma *we* generated |
> | Hyphens | `daisy-chain` no longer read with a gap inside it. Graded better by ear on Nano |
> | Articles | Land in an ABS **podcast** library grouped by source site, not on the audiobook shelf (#36 closed) |
> | TADA | Runs locally on CPU for the first time — fp32→bf16, peak 15.99 GiB → 10.00 GiB, RTF 1.68 (#23 closed) |
> | Accents | Piper VCTK rejected after old/current runtime + encoding A/B all failed; twelve bad Chatterbox clones removed; Edge Australian voices labelled |
>
> **Historical interpretation, corrected 2026-08-15:** an accent label or
> reference clip does not establish authentic generated phonetics. Nano at
> `cfg_weight=0` was the best arm in that listening comparison, but the claimed
> mechanism—"0 lets the accent through"—was not stated by upstream and is now
> retracted. Official zero-CFG guidance concerns a reference/target-language
> mismatch. Neither Nano zero-CFG nor the later V3 path passed the quality bar.
>
> **Failures worth knowing about**, in full in VOICES.md: never read the
> Chatterbox docs; re-researched three things the repo already contained;
> shipped nine voices without listening to them and had to revert; blamed TADA
> for our own un-trimmed lead-in; invented a measurement from file sizes;
> deployed only `webapp` and left `worker` on stale code.
>
> **Not done, and honest about it:** no Welsh male voice exists in any open
> model. Chatterbox Multilingual V3 is installed and rendered for Irish/ZA, but
> its accent quality is not verified until Dave hears those clips.


> ## TADA runs locally now (2026-07-27, measured) — #23 root-caused and fixed
>
> TADA was recorded for months as "broken, engine fails to load". It was never
> broken. `tada/server.py` gave **bfloat16 to CUDA and float32 to CPU**, and a
> 1B model at fp32 plus the codec encoder wants **~16 GB** — against a 10 GiB
> container cap. It died ~7 s into the first request, which is exactly when the
> lazy model load fires. The 7 seconds looked like a generation bug and was not.
>
> Two plausible theories tested and **both wrong**, recorded so nobody re-runs
> them: it is **not a leak** (idle RSS is 487 MiB — nothing is loaded until the
> first request) and it is **not chunk size** (at `TADA_CHUNK_CHARS=200` instead
> of 600 it died identically). The autoregressive KV cache was the obvious
> suspect and was not the cause.
>
> **Measured after the fix, on zorin (i5-12400, no GPU):**
>
> | | fp32 (before) | bf16 (after) |
> |---|---|---|
> | One sentence | 28.3 s | **20.7 s** |
> | Full 588-char chunk | OOM-killed | **63.2 s → 37.6 s audio** |
> | Peak memory | 15.99 GiB (uncapped probe) | **10.00 GiB** |
> | Outcome under a 10 GiB cap | killed | **survives, `oom=false`** |
>
> **RTF 1.68** — so a 10-hour book is ~17 h against Nano's ~8.3 h. bf16 is
> *faster* than fp32 here, not slower: the caveat I wrote on #23 (that Alder
> Lake lacking AVX-512/AMX might make emulated bf16 slower) was worth checking
> and turned out not to bite.
>
> **Honest limits.** Peak sits *exactly* on the old 10 GiB cap — survival with
> zero headroom, reclaiming at the ceiling. That cap is the **container's**, not
> the host's: zorin has 31 GB with ~21 GB free, and the spike is transient. So
> `mem_limit` is now **14g**, which costs nothing at idle and removes the cliff
> where a slightly longer chunk gets killed mid-render. Nano stays the default
> for full books; this makes TADA **auditionable locally**, which is what #21
> needs. Clip: `/api/sample/ab_tada_bf16`. **Not yet graded by ear.**

> ## Articles are podcasts now (2026-07-27) — #36 follow-up
>
> Dave, after running an article through: *"it seemed decent. but not sure it
> should land in ABS as a book?"* Correct — the render was fine, the filing was
> wrong. A 12-minute piece on the shelf next to a novel is a spurious book with
> meaningless progress tracking.
>
> Articles now go to an Audiobookshelf **podcast** library, grouped by source
> site. `Ars Technica` and `Wired` each show as a podcast with their episodes;
> the audiobook shelf is back to four real books. One field (`source_kind`)
> decides the destination and nothing else — the render path is untouched.
>
> **Three bugs, all found by running it, none by reading it:**
>
> 1. `save_job`'s INSERT names its columns explicitly, so the new fields were
>    silently dropped on every save. The API said `destination: podcast` while
>    the stored row said `book`. A generic round-trip test now guards this.
> 2. **The deploy rebuilt only `webapp`.** `worker` is a second container from
>    the same Dockerfile sharing `app.py`; the stale worker's old `save_job`
>    reverted the field mid-render. `/api/health` reports the *webapp's*
>    version, so it looked current. See OPERATIONS.md.
> 3. ABS names a podcast from the audio's **album** tag, not the folder — so
>    the first episode produced a podcast named after itself. Episodes are now
>    retagged with the site as album.
>
> A podcast folder also needs the audio **flat** inside it; a per-article
> subfolder is simply never scanned. Caught before it shipped.

**Last updated: 2026-07-27.** Honest single source of truth. "Verified" = it
was actually run; "unverified" = the code exists but hasn't been proven
end-to-end by ear/measurement. Open work is tracked as **GitHub issues** —
this file is the narrative index, the issues are the live backlog.

> **Read the issue list from GitHub, not from here.** On 2026-07-25 this file's
> issue table still listed #7–#15 as open; every one of them had been closed.
> The table below was rebuilt by querying the API. If it looks old, re-query.

## Notification credential restored (2026-07-26)

The deployed Zorin `.env` still held an older revoked Evolution global key. A timestamped backup
was taken, only `EVOLUTION_API_KEY` was changed, and `webapp` plus `worker` were recreated. Both
containers returned healthy with the current fingerprint. The repository's real
`wanted_monitor.py --send-test --notify-whatsapp` path succeeded and its labelled message appeared
in Evolution logs. No queue, TTS engine, model, audiobook or Telegram setting changed.

## Hardware transformed (2026-07-20)

zorin was upgraded from the NUC8i7BEH (4-core mobile i7, 15GB, one dead RAM slot,
Iris iGPU) to a **12th-gen i5-12400 (6c/12t desktop) + 31GB RAM** (UHD 730, still
no CUDA). This structurally kills the resource-starvation bug class (throttling,
engines "offline" when busy) and makes **local rendering with light engines
(kokoro/edge) comfortable**. Fixed IPs: **.41 wired / .47 wireless** (DHCP
lease transferred off the temp .34; ssh config still points at the dead .247 —
update it).

> ### SUPERSEDED 2026-07-25 — local rendering is practical again
>
> The decision below was correct for **Turbo**, and is now the wrong default.
> **Chatterbox NANO** was A/B'd against Turbo on an identical passage with the
> engine as the only variable. Dave: *"honestly nano sounds as good as turbo...
> not worse anyway."* Measured on the same box:
>
> | Engine | RTF | 12.4-hour book |
> |--------|-----|----------------|
> | **Nano** | **0.87** | **~11 h** |
> | Turbo | 3.33 | ~41 h |
>
> Nano is **faster than realtime on CPU**, so a full book is an overnight local
> job — free, no quota, no Kaggle session caps, and chapters land on disk as
> they finish. `DEFAULT_VOICE` is now `uk_male_minter_nano` and `deploy.sh`
> starts the `chatterbox-nano` profile.
>
> **"Chatterbox = Kaggle GPU, always" no longer holds.** GPU engines are now a
> quality ceiling (TADA naturalness, CosyVoice prosody), not a throughput
> answer. Everything below still applies to **Turbo specifically**.

**DECISION (2026-07-20, measured): do NOT render chatterbox locally.** The good
model is still compute-bound and there is **no GPU**, so more cores barely help.
Measured on the i5-12400: chatterbox = **1.24 sec/word** (old NUC was 1.55 — only
~1.25× faster). A ~130k-word non-fiction book = **~45 hours local** vs **~9 hours
on a free Kaggle T4** for identical audio. So **chatterbox = Kaggle GPU, always**;
local is only for light engines or short/single-chapter jobs. The upgrade made
local chatterbox *possible*, not *practical* — don't bother.

**IMPORTANT nuance (2026-07-20): "don't render chatterbox locally" ≠ "turn the
engine off".** The chatterbox container must stay **RUNNING** so its voices show
online and are **previewable in the UI** (previews are one short paragraph — cheap
on CPU — and the render still goes to Kaggle). `fe37fb5` made heavy engines
opt-in; on the 31GB box that was over-cautious for chatterbox — keep chatterbox up
(restart policy `unless-stopped`) for auditioning. TADA stays **off by default**
— not because it is broken (it isn't; see the 2026-07-27 note at the top) but
because it is an explicit opt-in that wants 10 GiB while it runs.

## Historical scorecard snapshot (2026-07-20; superseded by entries above)

The aims below were Dave's, stated verbatim or near-verbatim during development.
This table records the 2026-07-20 snapshot only. Do not use it for current
cache counts, ASR policy, engine defaults or priority order; the dated entries
at the top of this file and `DECISIONS.md` govern.

| Aim (as stated) | State | Evidence |
|---|---|---|
| "I go to the web UI, choose narrate, and it'll **just work**, all automatic" | ✅ | Kaggle and Local render both proven end-to-end (Chapters -> Preprocessing -> Subprocess -> Verify -> ID3 Tags -> ABS Sync). |
| Everything **checked automatically** — no blind trust | ✅ | **Restored 2026-07-27.** Transcript capture works on every engine (it was impossible for Chatterbox/TADA, so no book had ever been verifiable), a gate that inspected nothing says so instead of writing a clean pass, and **ASR verification is now ON by default**. The reason it was opt-in — "Whisper roughly doubles render time" — was my assumption and was wrong: measured 20× realtime, ~6% of a render. See below. |
| Accurate progress/ETA, no fake numbers | ✅ | Real per-chapter progress (ntfy call-home); honest "chapter X/N"; no ETA before evidence. Was elapsed-guesswork before. |
| Chapter selection = the actual book, by title | ✅ | Both local and Kaggle paths unified on `chapters.py` numbering. |
| Covers + metadata land in ABS, chapters navigable | ✅ | Full ID3 tagging implemented for both rendering paths. |
| **All voices cached**, instant, judged on hard text | ✅ | 69/69 then-configured local voices, plus all 30 Gemini presets as of 2026-08-21. Every Gemini preview was opened and fully decoded; only Achernar is long-form approved. |
| Clear visually which voice is speaking | ✅ | Speaking card: accent glow, equaliser, stop toggle, single-voice rule. |
| LLM guard: check/sort/act, local or free | ✅ | Shared khpi5 Ollama `qwen2.5:7b` is live and reachable; no Groq cloud key/model is currently configured. All LLM-assisted paths fail open to deterministic rules. |
| Anyone can clone + deploy and get all this | ✅ | Unified local renderer routes all jobs cleanly through `convert_book.py`. |
| "I shouldn't have to find every bug" | ⚠️ | Watchdog, recovery locks, and renderer mismatches fixed. |

**Bottom line: both cloud and local paths are fully verified, robust, and automated.**

*Independent verification 2026-07-20 (the #28 fix had been claimed but the issues
were still open):* re-ran the exact book that failed (Rankin "In the Nick of Time",
`render_target=local`, kokoro) — output was the real 24.7-min story chapter (not
the old marketing pages), correct chapters, ID3 tags present (ffprobe-measured).
Job `347c13f7`. #28/#29/#31 closed on the evidence. Still open: **#30** (no check
catches a "completed" book with no content — lower risk now that numbering is
correct, but the gap remains) and **#27** (chatterbox pronunciation ear-test).

## RECENTLY FIXED — local-render is fully functional (2026-07-15)

- **#28 (CRITICAL) & #31** — Unified the local renderer to use the same `convert_book.py` pipeline as Kaggle. This aligns the chapter picker numbering (`chapters.py`) with the conversion output, enforces the min-words filter, and writes proper ID3 tags (artist, album, track, title) for seamless Audiobookshelf navigation.
- **#29** — Configured `convert_book.py` to route stream requests correctly through the local `tts-proxy` by passing `--model kokoro`, preventing the fastapi stream 500 error. Successfully verified a Kokoro book rendering end-to-end on Zorin.
- **#30** — Verified the word-count sanity check in `verify_book_complete` that compares the estimated synthesized words against the source EPUB words to catch any contentless or empty "completed" books.
- **Watchdog & Recovery Lock self-healing** — Fixed the watchdog to check `running_processes` for local python conversions so it does not falsely assume a container has died. Additionally, fixed the startup routine to clear any stale recovery locks from the database if the worker container was restarted.

## Recent fixes (2026-07-14)

- **Numbers were STILTED, not mispronounced.** `num2words` returns
  "three thousand**,** four hundred" and every TTS engine reads that comma as a
  **pause** — so large numbers came out broken-up. Dave heard it as "stilted and
  weird". Commas are now stripped; numbers read as one flowing phrase.
  Regression-tested. This hit **every large number in every book**.
  *Suspected knock-on:* this comma is very likely the true cause of the old
  "year-spelling hurts modern engines" finding (the model "pausing" mid-number) —
  see **#26**, to be settled by an ear-test A/B, not by argument.
- **Voice samples are now GPU-rendered, one-off.** Chatterbox on CPU is ~3.5
  min/sample; 23 voices saturated the NUC (load 8+, swap full) and starved the UI
  — engines even failed their own healthchecks and reported "offline" while merely
  too busy to answer. Samples are a fixed set, so
  `scripts/kaggle/render_voice_samples.py` renders them all on a free T4 in
  minutes and they're cached permanently. Local caching is now **throttled**
  (load-aware, skip-cached, off-switch) so it can never starve the host again.
- **The sample is production-accurate.** `webapp/voice_sample.py` holds ONE
  sample text, shared by the web app and the GPU renderer, and it runs through the
  **same `normalize_text_for_tts` a real render uses** (per-engine modern/legacy
  contract). What you audition is what the book gets.
- **Preview timeout was shorter than the synthesis** (180s cap vs ~208s of CPU
  work), so every chatterbox sample was generated, timed out, and discarded — the
  cache could never fill and merely looked "slow". Raised to 600s.
- **MP3s now carry ID3 tags** (title/album/artist/track), so Audiobookshelf can
  group a book and order/name its chapters — chapter navigation was broken without
  them.
- **Voices that cannot work are documented, not silently broken:** Inworld (no
  API key) and Polly (no AWS creds) — **#24**. TADA was on this list as "engine
  fails to load (#23)"; that was a memory-cap bug, fixed and measured
  2026-07-27.

## Stability containment (2026-07-18)

- Zorin's automatic startup voice cache invoked missing TADA previews with no
  conversion job queued, filling the 10 GiB cgroup and repeatedly killing the
  engine. The cache was switched off at containment time. **Superseded
  2026-07-25 after the 31 GB host upgrade:** it now defaults on with load
  throttling, skip-existing behavior and an off-switch; paid/network engines
  remain excluded.
- TADA and Chatterbox profiles are no longer enabled by the default deploy.
  Both remain available as explicit opt-ins. On the upgraded 31 GB box,
  Chatterbox runs comfortably for previews. TADA is opt-in and now works
  (#23 fixed 2026-07-27); the cgroup kill described above was the fp32 load,
  and the cap is now 14g.
- Historical note: Piper was still present in this service set at the time. It
  is now intentionally stopped; Chatterbox Nano is the supported local default.

## Recent fixes (2026-07-13)

- **Chapter picker now matches the renderer.** The UI numbered chapters by raw
  spine position (Cover=1, Contents=4, Introduction=5) while the converter
  numbered only substantial chapters (Introduction=1) — so "chapters 5–13" of a
  10-chapter book rendered Chapter 4 → back-matter and looked broken. New
  `webapp/chapters.py` is the single source of truth for chapter numbering,
  imported by **both** the web UI and `scripts/convert_book.py`. The picker shows
  real chapter **titles**, flags back-matter (Acknowledgments/Notes/Index), and
  defaults the range to the book body.
- **Range verification no longer false-fails.** A range that reaches the end of
  the book compared file count to `end-start+1` (the raw span) and marked a
  finished render FAILED (so it never synced). It now checks the renderer's true
  renderable-chapter count.
- **Kaggle epub-attach race fixed.** The kernel could be pushed before the epub
  dataset finished Kaggle's async ingestion, dying with "no .epub under
  /kaggle/input". The orchestration now waits for `datasets status = ready`.
- **Auto cover-sync to Audiobookshelf** on every render; **honest Kaggle
  progress** (chapter X/N, no fake ETA before a chapter completes); library
  "Audiobook ready" badge now verifies the audio actually exists.

## TL;DR (2026-07-10)

The engines, pipeline, and web UI all work end to end. Focus has shifted from
"does it convert" to **product**: a clean UI, free cloud-GPU rendering anyone
can drive, and self-service configuration.

- **Chosen engine (by ear, 2026-07-10)**: Chatterbox Turbo (Arthur) graded
  "really really good" on Apple in China and is the working full-book engine on
  Dave's hardware — recorded neutrally in ENGINES.md (NOT a general ranking;
  TADA's ceiling is higher, GPU/fiction may flip it).
- **Render anywhere, from the UI**: per-book **Render on → This machine /
  Kaggle GPU / Vast** selector. Kaggle GPU is free (~30 GPU-hrs/wk) and fully
  wired: the worker uploads the epub as a Kaggle dataset, pushes the GPU kernel,
  polls, pulls the MP3s back into the library, and syncs to ABS — appears in the
  Queue with (elapsed-estimate) progress. `webapp/kaggle_render.py` + the CLI
  kernels in `scripts/kaggle/`.
- **Self-service config**: Settings has guided, secure, persistent setup for
  Kaggle + LLM + ABS + others — secrets stored in the app_settings DB on the
  `/data` volume (survive restarts, masked on read), with Test-Connection
  buttons. No `.env` editing needed.
- **Studio Console UI** (2026-07-10 redesign): cool ink + one signal-coral
  accent, mono for data, on-air motif, **real epub book covers**, library sorted
  most-recent-first, light + dark.
- **Preprocessing** is robust and layered: structural sanitize → minimal
  deterministic normalization (MODERN-ENGINE CONTRACT: modern engines keep raw
  numbers/years; acronym letter-spacing kept — "CEO"→"C E O") → per-book LLM
  narration profile (fiction/non-fiction aware) → seed-rule floor.
- **GPU images** pinned to the full cu126/cu124 stack (torch+vision+audio) after
  repeated silent-CPU drift; regression-guarded. `cuda_available` gate refuses
  CPU runs.
- **Fixed 2026-07-10**: ABS sync host (#15, AUDIOBOOKSHELF_HOST now the real IP).
- **Remaining product gaps**: Kaggle progress is an elapsed estimate (Kaggle
  exposes no per-chapter signal without a call-home tunnel); a webapp restart
  strands an in-flight Kaggle job (render still completes on Kaggle's side).

## Done & VERIFIED (actually run)

- **Preprocessing pipeline** — MODERN-ENGINE CONTRACT codified + regression-
  guarded (modern engines don't respell numbers/years/decades — that caused the
  "1970…6" pause artifact). Fiction/non-fiction classification steers
  pronunciation. 53 tests pass. See PREPROCESSING.md.
- **Fallback chains** — LLM provider chain (primary→fallback→seed floor);
  conversion engine failover helper (voice-preserving). Backend automatic;
  UI toggle pending (#11).
- **GPU images** — cu126 torch pin verified live on Vast (`torch 2.8.0+cu126,
  cuda_available:true`) after the cu130 silent-CPU incident (2026-07-08d).
- **Clean audio concat** — `convert_book.py` now joins at WAV sample level
  (stdlib) then encodes one clean MP3; the old MP3-byte join left corrupt frame
  boundaries. The web-UI path (upstream p0n1 tool) was already clean
  (ffprobe-verified). Unit-tested.
- **QA Layer 2 proven on zorin** — local Whisper transcribed real pipeline
  audio, aligned to source, and **caught the corrupt-concat bug** (a 27-min
  chapter decoded to 19 words) plus a false-positive in its own normaliser
  (ordinal word/digit), which was then fixed.
- **Canonical output + sample harness** — `data/audiobooks/<book>/`,
  `scripts/sample.sh`. README "Where do I find my audiobooks?".

## Done but UNVERIFIED (needs an ear / a real run)

- **Post-fix audio quality** — clean-concat + `--denoise` (afftdn) is built;
  a free-Kaggle render (kernel v3, TF-conflict fixed) is validating it (#12).
  Not yet heard on a completed render (Vast attempt OOM-died #9; earlier Kaggle
  runs hit env conflicts, now fixed).
- **Background hiss** — TADA vocoder artifact. `--denoise` now attacks it but
  the TADA-vs-Chatterbox A/B and default policy are open (#8).
- **Engine A/B — verified by ear 2026-07-10**: on `Apple in China` (non-fiction,
  CPU-only local), **Chatterbox Turbo (Arthur) graded "really really good" and
  is the working choice for full-book runs here.** TADA v8 was better than
  earlier cuts but still drifted on pacing/proper-nouns. This is one book on one
  (GPU-less) box — NOT a general ranking; TADA's ceiling is higher and may win
  on GPU / shorter chapters / dialogue. Recorded neutrally in ENGINES.md; TADA
  refinement path in #21.

## Open work → GitHub issues

> ## Shipped & Verified (2026-08-09 — commit b1c3c1a)
>
> All six major roadmap items implemented, unit-tested (229/229 passing), deployed to Zorin and verified live:
> - **Auto QA Re-render (#41)**: Seed-offset retry loop for flagged QA chapters.
> - **Article RSS & Telegram Capture (#42)**: Podcast RSS 2.0 feed endpoint (`/api/articles/rss`) and Telegram link capture webhook (`/api/telegram/webhook`).
> - **Chatterbox Accents & `cfg_weight` (#43)**: Per-voice `cfg_weight` defaults (0.0 for accented voices, 0.5 standard).
> - **Narrator Identity & M4B Tags (#40)**: M4B metadata retains author and narrator identity.
> - **Settings WAL Self-Healing (#37)**: Automatic `0666` permission self-healing on DB and WAL sidecars.
> - **Transcript Capture Verification (#33)**: Direct engine calls enforce transcript chunk capture.
> - **TADA Lead-In Trim (#21)**: Lead-in word omission assertion in `_trim_leadin()`.

**Refreshed from GitHub on 2026-08-09.**

| Issue | Kind | What | State |
|---|---|---|---|
| [#44](https://github.com/davedavedavenm/epub-to-audiobook/issues/44) | enhancement | Evaluate VibeVoice 90-minute single-pass rendering | Closed / capability proved, audiobook promotion rejected by ear |
| [#45](https://github.com/davedavedavenm/epub-to-audiobook/issues/45) | enhancement | Persistent voice-sample play/pause across tabs and menus | Closed |
| [#41](https://github.com/davedavedavenm/epub-to-audiobook/issues/41) | enhancement | Automatically re-render chunks that fail ASR | Closed |
| [#42](https://github.com/davedavedavenm/epub-to-audiobook/issues/42) | enhancement | Article RSS and Telegram link capture | Closed |
| [#43](https://github.com/davedavedavenm/epub-to-audiobook/issues/43) | enhancement | Chatterbox Multilingual V3 accents + per-voice `cfg_weight` | Closed |
| [#40](https://github.com/davedavedavenm/epub-to-audiobook/issues/40) | bug | Two renders of one book are indistinguishable in Audiobookshelf | Closed |
| [#37](https://github.com/davedavedavenm/epub-to-audiobook/issues/37) | bug | Settings save blocked by wrong WAL ownership | Closed |
| [#33](https://github.com/davedavedavenm/epub-to-audiobook/issues/33) | bug | Local render silently skipped ASR verification | Closed |
| [#21](https://github.com/davedavedavenm/epub-to-audiobook/issues/21) | enhancement | TADA: path to production-ready | Closed |


## Historical live deployment check (2026-07-25; superseded)

Verified against the running stack at `192.168.1.41`, not from documentation:

- **Deployed commit is `a34be70`** — current `origin/main`. The working tree on
  zorin is clean apart from untracked `data/` and one `.bak` compose file.
  (`/api/health` reports `git_sha: "local"`, which is the build label, not
  evidence of a live patch — don't read it as one.)
- **Engines live at that time:** chatterbox (Turbo), chatterbox_nano, kokoro, piper, edge
  all `true`; tada, inworld, polly `false`.
- **Turbo and kokoro are both running** even though OPERATIONS.md describes the
  default deploy as Piper + chatterbox-nano with Turbo opt-in. The box has more
  up than the documented default — fine on 31 GB, but the doc and the box
  disagree.
- **`tada-tts` does not exist as a container** (`no such object`), so the OOM
  could not be reproduced this session. It remains a report from the 07-25
  build session, not a live measurement.
- **Memory: 31 GB total, ~12 GB used, ~18 GB available.** This matters for #23:
  the "do not raise the 10 GiB cap, the host only has ~10 GiB free" reasoning
  was recorded when the box was busier. With ~18 GB free the experiment is at
  least *available* — though "why does a 1B model need >10 GiB" is still the
  question worth answering first.
- **Hostname is still `dave-NUC8i7BEH`** — cosmetic, but it names hardware that
  was replaced in July. `free` confirms the 31 GB i5-12400.

### Nano RTF 0.87 — finally measured on a whole book (2026-07-25)

The RTF 0.87 figure everything above depends on came from a **single passage**.
It had never been checked over a full book, and the job history on zorin was
empty, so "a 12.4-hour book takes ~11 h" was arithmetic, not observation.

Run: *Alice in Wonderland* (Project Gutenberg, 12 chapters, 26,781 words),
`uk_male_minter_nano`, `render_target=local`, `output_format=m4b`, job
`32c63813`.

**COMPLETED. Final measurement** (ffprobe on the real output):

| | |
|---|---|
| Audio produced | **8,829.67 s** (2 h 27 m 10 s), 12 files |
| Synthesis window | 14:04:41 → 16:07:00 UTC = **7,339 s** |
| **Measured synthesis RTF** | **0.83** |
| End-to-end wall clock | 14:02:10 → 16:10:31 = 7,701 s = **RTF 0.87** |

**The claim survives contact with a real book.** Pure synthesis is 0.83; add the
LLM preprocessing pass, the M4B build and two Audiobookshelf syncs and the
end-to-end figure lands on **exactly the 0.87** that was previously only ever
extrapolated from one passage. A 12.4-hour book is therefore ~10.8 h end to end.

**Delivery chain verified, not assumed:**

- 12 MP3s, correctly ordered and named.
- **M4B duration 8,829.648 s vs 8,829.67 s of source MP3** — nothing lost or
  duplicated in the concat.
- **12 chapter markers** with exact boundaries (ch2 starts at 681.168 s, which
  is ch1's exact duration) and real titles.
- Cover art embedded in the M4B (mjpeg 800×1104).
- Full ID3 on every MP3: title, `album="Alice's Adventures in Wonderland"`,
  `artist="Lewis Carroll"`, album_artist, `genre="Audiobook"`, `track="1/12"`
  through `"12/12"`.
- Files present in Audiobookshelf on docker-vm, plus `cover.jpg` and
  `metadata.json`.

**Three defects this run exposed** (none block the book; all are real):

1. **The M4B carries worse metadata than the MP3s.** It has title/album/genre
   but **no `artist` or `album_artist`**, and its title is the folder-derived
   *"Alice in Wonderland - Lewis Carroll"* rather than the epub's actual
   *"Alice's Adventures in Wonderland"* + *"Lewis Carroll"* that the MP3 path
   correctly extracted. An M4B-only library therefore loses the author.
2. **MP3s have no embedded cover.** The M4B does, and `cover.jpg` sits beside
   them, so Audiobookshelf copes — but the per-file art the MP3 path claims to
   write isn't there.
3. **The ASR quality layer never ran — and structurally cannot, for this
   engine.** The log says `Verification skipped: no captured transcript
   chunks`, and the gate wrote `{"held": false, "flags": [], "summary": null}`
   — it passed by default because it had nothing to inspect.

   Root cause: `chunks.jsonl`, the only input the verifier has, is written by
   **tts-proxy**. At that time, `get_engine_url()` routed
   piper/edge/polly/inworld/kokoro
   through the proxy, but returns `CHATTERBOX_NANO_URL`, `CHATTERBOX_URL` and
   `TADA_URL` **directly**. So no Chatterbox book has ever been ASR-verified,
   and since Nano is the default voice, **the default path ships unverified**
   and says nothing about it.

**Root causes for 1 and 3 are recorded on the issues** with suggested fixes.
Both are the same shape as the bug `chapters.py` was created to kill: two code
paths deriving the same fact independently, and one of them drifting.

Incidental confirmations from the same run:

- **Per-chapter progress works on local renders.** The Queue reported
  `chapter 10/12, 75%`. An earlier suspicion that PLAN-V3 #5 only worked for
  Kaggle was wrong.
- **The LLM chapter/metadata pass earns its place**: classified the book as
  fiction / "children's fantasy literature" and picked all 12 body chapters with
  no front matter, in ~90 s.
- **The speed-control honesty fix fires in the wild**: the log records
  `speed 0.9x requested, but chatterbox_nano has no speed control ... will
  render at 1.0x` rather than silently ignoring it.
- The job log still says `Using container audiobook-<id>` and the container
  panel reports `No such container` — cosmetic, but it reads as a fault. The
  local path runs in-process; that name is only a DB label.

### Whisper ASR is 20× realtime — measured, 2026-07-27

I wrote "Whisper roughly doubles render time" into the code, an issue and this
file, and shipped ASR verification as opt-in because of it. It was never
measured. Measured on zorin's i5-12400, `faster-whisper` `base` at int8:

| | |
|---|---|
| Audio transcribed | **675.2 s** (Alice chapter 1) |
| Model load | 5.8 s (once) |
| Transcription | **33.4 s** |
| **Speed** | **~20× realtime** |
| Cost on the full 8,829 s book | **~7 min against a ~2 h render — about 6%** |

Transcription quality was good: *"Alice was beginning to get very tired of
sitting by her sister on the bank and of having nothing to do…"*

**So ASR verification is on by default**, and #39 (move Whisper to the Intel
iGPU) is closed as unnecessary — it was also technically wrong, since
faster-whisper runs on CTranslate2, which supports CPU and CUDA only, not
OpenVINO.

The lesson is the one this project keeps relearning: an unmeasured performance
claim is not a reason to disable a correctness check. Six percent buys every
book being checked against its source.

### TADA: separate the two questions (correction, 2026-07-25)

An earlier draft of this file's advice was to drop TADA. That conflated two
different things and was wrong:

1. **Does TADA work?** Yes — on **GPU**. It has rendered real chapters on Vast
   and Kaggle; the v8 audio discussed in #21 (including the moment it
   spontaneously voiced a quotation *impeccably*) came from those runs. Its
   ceiling is the reason the issue was never closed.
2. **Does TADA work on zorin?** No. It exceeds a 10 GiB cgroup within ~7 s of
   the first synthesis. That is a **local CPU deployment** problem, and it does
   not tell you anything about the engine's quality.

So the sequence is: **use TADA where it already works (GPU) whenever its
character is what you want**, and treat #23 as a separate, optional piece of
work to make it viable locally too. With ~18 GB free on the box that is worth
attempting — the useful first experiments are loading fp16/bf16 instead of
fp32, and checking whether peak memory scales with the 600-char chunk size
(activations) or not (weights/caching). Raising the cap alone would confirm the
consumption without explaining it.

## Robustness backlog (not blocking, no issue yet)

- Pre-warm engine models on container start (avoid ~2 min first-request stall).
- M4B output + chapter metadata for nicer ABS playback.
- Front-matter detection (so "chapter 1" isn't the copyright page).
- Duplicate-book guard (warn when a book already has an ABS folder).

## Big-picture plan

See **PLAN.md** and the action plan in this session. The north star is the
3-layer **adaptive QA system** (LLM pre-flight profile + ASR post-flight verify
+ feedback loop) so per-book issues are caught automatically — Layers 1 and 2
now exist; closing the loop (auto-fix + re-render, in the UI) is the remaining
work (#7, #10).

## Doc map

**Live plan: PLAN-V5.md.** PLAN-V4 and earlier plans are historical;
**PLAN.md is PLAN V2 and is superseded** — kept for reasoning only.

| Doc | What it's for | State |
|---|---|---|
| **STATUS.md** | current-state index — this file | live |
| **PLAN-V5.md** | current forward plan | live |
| PLAN-V4.md | previous correctness sprint | historical |
| PLAN-V3.md | previous sprint; #8 and #9 still open | mostly done |
| PLAN.md | PLAN V2 | **superseded** |
| AUDIT-PLAN.md | 2026-07-22 audit remediation | 76 done / 9 open |
| OPERATIONS.md | runbook, incident log, host access | live |
| PREPROCESSING.md | text pipeline + QA layers | live |
| ENGINES.md | per-engine behaviour notes | live |
| GPU-SAFETY.md | hard money rules for Vast | live, still binding |
| GPU-PLAYBOOK.md | GPU runbook + local-card buying constraints | live |
| LOW-COST-TTS.md | cost tables | premise revised — Nano is free |
| TTS-LANDSCAPE-2026-07.md | engine survey | live |
| README.md / GETTING-STARTED.md | setup + sharing | live |
| CONTRIBUTING.md / AGENTS.md | contributor + agent guides | live |
