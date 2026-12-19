# Zorin Starlette engine candidates

15 December 2026 · CVE-2026-48710

The [Starlette advisory](https://github.com/advisories/GHSA-86qp-5c8j-p5mr) lists 1.0.1 as the fixed release. Kitten, Pocket, Gemini and the proxy already run Starlette 1.10.0. The table records the five candidates staged separately on Zorin. Every active service below retained its original image and container ID, and each reported zero restarts.

| Engine | Running image SHA-256 | Staged image SHA-256 | Staged tag |
| --- | --- | --- | --- |
| Reverb | `bae3859e0e0317c06efbde1146f558f2942e7da5a5e0436c5934094503d598c1` | `9ac5808583ad253ace808a18b09fd138f0875f0a993796dd76f3dcb591932099` | `epub-to-audiobook-reverb:54a123f-canary` |
| OmniVoice | `18d3f049786ef4ecbe591a3ed67ac52fcae08b1500facb30988375e01582f579` | `e08f2e014d035133084f7422dfed645db88ed3e2e4b679d8082c8a42e821d95b` | `epub-to-audiobook-omnivoice-tts:54a123f-canary` |
| Kokoro | `f2b9e8a9e9980494d4f8c64ec2878cc87016eb5e5a2c6c29443f57671baea474` | `0a7552c5d0b1332f7251f254f146dafa8cff323270348fa96e83a6fd5c4dbffe` | `local/epub-kokoro:0.2.2-starlette-canary` |
| Chatterbox Nano | `8ec70a287511e40258369ed4a389113d696e8efaa18c8fad04512837f85148b7` | `b9443037cfeff17e38fdf9dbd10273551c7412fc831a79bdeaaa08c3f36bff43` | `local/epub-chatterbox-nano:starlette-canary` |
| Chatterbox Turbo | `aa8ab718456dd82b9e840ecf5bb4473733e83e692c34bfb37719cdf7c9b7b809` | `824c89b9002e8f888bd8cbb8b0dc7e6c83063a4bbd683515b0f083ab469ff6a3` | `local/epub-chatterbox-turbo:starlette-canary` |

The live CPU narrator image also has Starlette 1.10.0 and Tontaube has 1.6.0. The ZONOS3, web and worker Python environments have no Starlette package.

## Rebuild the dependency layers

Verify the input image ID before using a local tag in `FROM`. Download only the pinned wheels into a separate wheelhouse and verify their SHA-256 digests against PyPI release metadata. Build with `--pull=false --network none`. Reinstall or upgrade only the listed dependencies. Preserve the default user, command and entrypoint, and run the image's own package consistency check.

### OmniVoice and Reverb

Use source commit `54a123fd401a683833bcab0ca8326ced3ad3ecba` with [OmniVoice's requirements](omnivoice/requirements.txt) and [Reverb's requirements](reverb/requirements.txt). The services use CPU models. OmniVoice keeps the [pinned adapter revision](https://github.com/k2-fsa/OmniVoice/tree/468e927ba3716cd8dd86421148dfb3046e9f9d7b) and the already cached `k2-fsa/OmniVoice` snapshot `c5fdb5ccb189668d56333f77ba2629f4cd7535f4`. Reverb uses the [pinned stock Reverb model](https://huggingface.co/software-mansion/Reverb-TTS), INT8 English male narrator preset and its existing noncommercial-use attribution.

For a derived image, the framework packages are `fastapi==0.168.1`, `starlette==1.10.0` and `opentelemetry-api==1.46.1`. The original `server.py` files matched the repo source after line-ending normalization. OmniVoice's offline Dockerfile uses the verified original base with the following layer, then restores `USER appuser`.

```dockerfile
USER root
RUN --mount=type=bind,source=wheels,target=/wheels \
    python -m pip install --no-cache-dir --no-index --find-links=/wheels \
        fastapi==0.168.1 starlette==1.10.0 opentelemetry-api==1.46.1 && \
    python -m pip check
USER appuser
```

The staged Reverb image carries both its base ID and source revision in the OCI labels. Its model remains the snapshot `72be799c8fb6d56a206d260b425c48bf3bd5943d`, with the existing read-only Hub cache mount and codec snapshot `0e3a9177c2991016b8e5e17d23aa474ee665bef2`.

### Kokoro

Use the [upstream Kokoro-FastAPI image](https://github.com/remsky/Kokoro-FastAPI/releases) `ghcr.io/remsky/kokoro-fastapi-cpu:v0.2.2` with manifest digest `sha256:76549cce3c5cc5ed4089619a9cffc3d39a041476ff99c5138cd18b6da832c4d7`. Keep Python 3.10 and the existing Kokoro, Misaki, CPU Torch and model files.

1. Copy `/app/pyproject.toml` and `/app/uv.lock` from that exact image. Replace `fastapi==0.115.6` with `fastapi==0.162.5`. Add `starlette==1.7.0` and `opentelemetry-api==1.46.1` to the same dependency list.
2. Run `uv lock --python 3.13` with uv 0.13.13. On Windows set `PYTHONUTF8=1` for the lock process because the pinned Kokoro Git package's build script reads its README using the default encoding. Verify the lock retains every existing dependency source. The only version changes were FastAPI and Starlette. Added releases were the telemetry API, typing inspection 0.4.2 and annotated-doc 0.0.6 for Python 3.10 or 0.0.7 for newer interpreters.
3. Copy the updated project and lock over `/app/` in the derived image. With uv from the original image, install wheel 0.45.1 temporarily into `/app/.venv`. Install the five pinned runtime wheels into that environment. Rebuild the editable Kokoro project with `uv pip install --python /app/.venv/bin/python --no-index --no-deps --no-build-isolation --reinstall-package kokoro-fastapi --editable /app`.
4. Uninstall the temporary wheel package, run `uv pip check --python /app/.venv/bin/python`, then set `UV_NO_SYNC=1` and restore `USER appuser`. The [uv run setting](https://docs.astral.sh/uv/reference/cli/#uv-run--no-sync) keeps the checked image environment in use at startup. The original entrypoint also confirmed its model files were already valid in the canary logs.

### Chatterbox Nano and Turbo

Use the [same pinned upstream Chatterbox source](https://github.com/resemble-ai/chatterbox/blob/5de7a54aa4e5e2baadb0182dde554908b48b85c2/pyproject.toml) as both running images. Change its project version from `0.1.7` to `0.1.7+homelab.1` and its dependency from `gradio==6.8.0` to [`gradio==6.15.1`](https://pypi.org/project/gradio/6.15.1/). Build the universal wheel with `python -m pip wheel --no-deps --wheel-dir ./wheels .`. All 50 packaged Python source files matched the pinned source.

For each base separately, install the three framework wheels above and `gradio==6.15.1`, `gradio-client==2.5.0` and `hf-gradio==0.4.1` with offline pip. Replace Chatterbox with its rebuilt wheel using `pip install --no-index --no-deps --find-links=/wheels 'chatterbox-tts==0.1.7+homelab.1'`. This preserves the installed Perth 1.1.0 checkout at `ff1c8ac55a976971245cdd53c18d6131ca00d993`, whose upstream wheel requirement still refers to the Git branch. Both final builds passed `pip check`. Preserve each deployed wrapper separately. Their `server.py` files differ even though the model package commit matches.

## Runtime evidence and rollout gates

OmniVoice reached health and OpenAPI with six available voices and rejected an empty speech request with 422 on the staged image. Model import crossed the 3% full I/O guard at 3.59% before returning audio. Kokoro verified its upgraded framework and existing files, then still crossed the same guard after a paced model and library warm-up and a quarter-core start. Reverb's existing candidate also stopped during its bounded start. Neither Chatterbox image produced speech in these initial trials. See the [18 December results](#18-december-chatterbox-evidence-through-1808-utc) for the later speech and rollout outcomes.

Disposable test and warm-up containers were removed. Prepared Dockerfile inputs, pressure logs and image tags remain available under `/tmp/zorin-starlette-work.s9vUp4qQ` and `/tmp/zorin-starlette-speech.*` on Zorin from this session. The UI returned HTTP 200 after each stop. Keep further runs serial and staged off Zorin where possible. Before activating on Zorin, require an idle render lane, quiet I/O and memory, the original pressure and health guards, the exact published or local image ID, usable speech checked against its input, the existing preview hash checks and prepared rollback.

Both active OmniVoice and Turbo containers reference the expired `/tmp/studio-voices-nov27.sa68rn9a/reuse-engines.yml` layer. The current tracked base and normal override matched the live environment and resources. A durable image override for Turbo must preserve its distinct wrapper and image. Use distinct derived tags for Kokoro and the Chatterbox variants and leave upstream tags mapped to their original releases.

Before a single-engine swap, save its exact running image under a unique rollback tag, snapshot the service's effective mounts, ports, environment, health checks, CPU and memory controls, and preview hashes, and dry-run the selected Compose service. Recreate only that service with `docker compose up -d --no-deps --no-build --pull never SERVICE` using its verified Compose files and candidate tag. On regression, point that same release input at the rollback tag and repeat the single-service command. Verify the service health, queue, other container IDs and selected preview hashes after activation or rollback.

## Persist a Zorin release

Use [the Zorin audio overlay](docker-compose.zorin-audio.yml) with the two normal Compose files. Its five local image selectors are explicitly scoped to Zorin. The overlay removes their build targets and disables pulling for those selected services, so a later general deploy can retain the exact verified local images.

Select the exact local tag for each approved engine with its `ZORIN_*_IMAGE` variable in the Zorin stack’s `.env`. Once overlay selection is verified against live Compose, record `COMPOSE_FILE=docker-compose.yml:docker-compose.override.yml:docker-compose.zorin-audio.yml` on Zorin. Preserve the original `.env` settings and record the previous selection for rollback. Docker Compose reads this order for normal deploy and status commands.

Set the image selector only for an engine that passed its own speech and rollback gates. Keep the previous tag, observed configuration and any preview fingerprints with each deployment receipt. Check the selected service and exact image ID immediately before and after every single-service recreation.

## 16 December Kokoro release

At 07:34 UTC Zorin accepted Kokoro image `0a7552c5d0b1332f7251f254f146dafa8cff323270348fa96e83a6fd5c4dbffe` in container `a01d7f0a76bf86dc7e467a3a282b9084a822c91465dcba354383eef6b74e4cc3`. It runs FastAPI 0.162.5 and Starlette 1.7.0. The isolated image returned 67 voices, handled OpenAPI, rejected the empty speech request with HTTP 422, and stayed within the host guard at 2.42% peak full I/O pressure. The warmed release kept the same image, model, mounts, ports and preview selection through the live speech check.

Both generated takes transcribed as “The silver lantern glowed beside the quiet river.” The live 3.683-second mono WAV had SHA-256 `4ca24eace703a3c7da5323685480581350ec4b6ec436d028a553f07dc9c99443`. The preview status and hash matched, the other running container IDs matched, and the queue resumed in its original state. Kokoro was healthy with zero restarts.

The fresh receipt is at `/home/dave/epub-audio-release-backups/20261216-kokoro.3GblAKZ9` on Zorin. `COMPOSE_FILE` selects the two normal files plus the tracked Zorin overlay at `38090518210d384d5161ef8623330f76c8f1151d`. `ZORIN_KOKORO_IMAGE` selects `local/epub-kokoro:starlette-20261216-0a7552c5d0b1`. The old image is held as `local/epub-kokoro:rollback-20261216-f2b9e8a9e998` and can also be recovered from the verified vendor digest above.

Two guarded switches exercised the rollback. Compare absent optional DNS lists and empty lists as equivalent. Normalize CRLF in the transcript acknowledgement before comparing its digest. Both returns to the original image passed health, and the last switch passed the normalized configuration and speech checks before persisting the image selection.

## 17 December cache diagnostics

Reverb's morning canary reached the 400-second runtime warming deadline during the Torch package pass. Its cgroup recorded 350,482,432 SATA read bytes and 8,192 NVMe read bytes. Host full I/O pressure peaked at 1.32% and host swap-out did not rise. The model stage, readiness and speech gates were still pending. The isolated container was removed. The serving container, fleet IDs, queue and fallback checksums matched the starting state. The protected receipt is `20261216-pending-audio/20261217-reverb-paced-start.W7DScosw` under `~/epub-audio-release-backups/`.

[The cache helper](scripts/audio_runtime_cache.py) records present file-backed page offsets from the idle serving process's mappings without reading their contents. On 17 December the original Reverb process had 106.64 MiB of present pages across 72 mapped runtime files under `/usr/local/lib`. This included 67.80 MiB of the 419.88 MiB Torch CPU library and 13.79 MiB of the 31.34 MiB Torch Python library. The three older processes had 1.88 MiB (Nano), 1.50 MiB (Turbo) and 1.18 MiB (OmniVoice) present in their page tables. These are snapshots. Shared cache residency can exceed the pages still mapped by each process, and startup may touch other ranges. [Linux pagemap](https://docs.kernel.org/admin-guide/mm/pagemap.html) · [Linux mincore](https://man7.org/linux/man-pages/man2/mincore.2.html).

Capture a manifest inside the exact serving engine with `audio_runtime_cache.py capture --pid 1 --root /usr/local/lib`. Check the running and staged image IDs and verify that the manifest's runtime input files came from unchanged image layers. Inspect those offsets using `inspect --root /usr/local/lib --manifest MANIFEST`. Inspect complete pinned checkpoints independently with `inspect --root /data/hf/hub --full-file FILE` for each file. For each call, run as the verified owner of the selected files. A cache observation can change while the host runs other work.

Run `warm` only within the supervised, capped disposable container, using the same input selectors and an explicit `--max-mib` and `--seconds`. It reads missing, selected page runs in requests of at most 1 MiB, paces requests at 14 MiB/s, logs per-file misses and verifies the file again after warming. The host monitors still cover PSI, available memory, swap-out, queue activity, concurrent scanners and UI latency. The separate cgroup counters report the charged physical reads. Use the same capped cgroup for startup and the exact readiness, denial and speech checks. Recheck the owned model files immediately before starting the engine. Keep the existing Reverb handoff and checksums under the protected release directory.

### Nano isolated run

At 20:09 UTC the exact staged Nano image `b9443037cfe` started a network-isolated process with a 0.5-core budget, 6 GiB memory, zero container swap and device read limits of 22 MiB/s. The new reader warmed 425,828,185 missing Torch CPU bytes and 27,854,993 missing Torch Python bytes in 44 seconds. Its first model file then reached full residency after reading 869,899,204 missing bytes. At 20:15:07 the host swap-out guard stopped the run during the second model file. The system counter rose from 7,095,097 to 7,095,339 pages. Peak host full I/O avg10 was 0.77%, and memory full was 0.00% at the stop. The run stopped before readiness, the invalid speech request and transcription.

The disposable was removed. The original Nano container ID, image, start time and zero restarts matched the baseline. Both the running UI and worker reached its Nano CPU health route with HTTP 200. The preview hash and other running IDs matched, and the queue remained unpaused and empty. `20261217-nano-canary.PwtbKC3h` under `~/epub-audio-release-backups/` holds the receipt. The shell's exit trap wrote a footer through the warm-stage stdout redirection after the initial receipt checksum, affecting one file. The original checksum and a verified `settled.sha256` are both preserved. The exact shell and manifests are in `20261217-audio-targeted.AJweIc64`. For a later guarded run, send the exit footer to an independent output descriptor and verify child output has stopped before hashing.

### Host swap evidence and live package readback

Zorin used 7,684 MiB of its 8,191 MiB NVMe swapfile. There were no active zram devices. Current cgroup allocations included 2,068 MiB for Ollama, 1,556 MiB for Tontaube, 1,482 MiB for ZONOS3, 1,118 MiB for the user application slice and 438 MiB for Nango Elasticsearch. At 20:15:01 the journal recorded the existing container watchdog and Calibre sync invocations. The system-level change is 242 pages (968 KiB). The disposable's own swap limit was zero, and the before/after receipt contains host counters only. The cgroup figures are current allocations and cumulative counters. Per-cgroup attribution for the 242-page event remains unknown.

| Running engine | Starlette | Dependency that rules out a standalone Starlette upgrade |
| --- | --- | --- |
| Chatterbox Nano and Turbo | 0.52.1 | Chatterbox 0.1.7 pins Gradio 6.8.0, which requires Starlette below 1.0. |
| OmniVoice | 0.46.2 | FastAPI 0.115.12 requires Starlette below 0.47.0. |
| Reverb | 0.47.3 | FastAPI 0.116.1 requires Starlette below 0.48.0. |

The live metadata read confirmed all four originals were healthy with zero restarts. Docker confirms the full original filesystem layer chain is the prefix of each staged image, and the original user, command and entrypoint match each candidate. The pinned framework rebuilds above are the dependency-only repair. They still need a verified rollout because a change to those dependencies must take effect in a fresh engine process. Keep the existing per-engine caller, denied-input, real speech, transcript and rollback gates.

### Paired memory evidence

Use [audio_memory_evidence.py](scripts/audio_memory_evidence.py) alongside the protected maintenance runner. Use short service labels and resolve the exact cgroup v2 paths from verified service or container identities before capture. Take both snapshots on the same boot. Save the after snapshot immediately after the probe and, if the runner is holding a disposable, before its teardown. Use the same selected labels for both snapshots and retain the JSON files with the protected receipt.

```bash
python3 scripts/audio_memory_evidence.py snapshot \
  --cgroup ollama=/system.slice/ollama.service > "$receipt/memory-before.json"
# Run the separately approved, guarded probe here.
python3 scripts/audio_memory_evidence.py snapshot \
  --cgroup ollama=/system.slice/ollama.service > "$receipt/memory-after.json"
python3 scripts/audio_memory_evidence.py compare \
  "$receipt/memory-before.json" "$receipt/memory-after.json" > "$receipt/memory-delta.json"
```

Snapshots include host swap-out pages, available and free RAM, free and total swap, and memory and I/O pressure averages and cumulative stall time in microseconds. RAM and swap sizes are in KiB. Cgroup snapshots include current charges, anonymous and file-backed memory, swap, and available lifetime peaks in bytes. The files contain aggregate counters, an ephemeral boot ID and cgroup directory identities. Use service names for labels because the labels appear in the receipt.

Compare reports net changes. A decrease in a cumulative counter or peak makes that delta unavailable. A missing or replaced cgroup has no comparable delta. A lower current swap charge is a change in allocation, and host swap-out pages measure activity across the whole machine. Use these readings to describe the interval alongside the existing guard and time-stamped evidence. They cannot identify the writer of a host swap-out or replace guard readings. [Linux PSI](https://docs.kernel.org/accounting/psi.html) · [Cgroup v2 memory interfaces](https://docs.kernel.org/admin-guide/cgroup-v2.html#memory-interface-files)

## 18 December swap and staging evidence

At 06:39:43–06:42:43 UTC, the paired collector recorded no swap-outs, with about 13.4 GiB of available RAM and 243 MiB of free swap. Before the next probe opened a receipt, full I/O pressure reached 5.84% and the protected admission check rejected it. By 06:43:15, swap-out had increased by 62,204 pages and free swap had fallen to 2 MiB while available RAM was 13.7 GiB. At 06:54 the host had just 24 KiB of free swap. No engine, cache warmer or disposable container was started. The idle receipt and cgroup observations are under `~/epub-audio-release-backups/20261218-idle-memory.uQUx5COw` and `20261218-swap-attribution.ET4Ke03c` on Zorin.

The largest measured swap charges at 06:49 were Ollama (2,130 MiB), Tontaube (1,809 MiB), ZONOS3 (1,484 MiB) and Nango Elasticsearch (432 MiB). The observation started after the burst, so its allocation readings cannot identify the activity that caused it. The 06:40–06:50 `sar -W` interval independently showed 105.17 pages/s of swap-out. Five retained image containers were in `Created` state and no diagnostic helper was running.

Locally, Python 3.12 with FastAPI 0.168.1, Starlette 1.10.0, OpenTelemetry API 1.46.1 and the staged Chatterbox Gradio pins passed the [four tracked wrapper tests](tests/test_speech_wrapper_api.py). Each returned 200 for health, the selected voice and OpenAPI, 422 for missing input, and exactly the synthetic WAV samples supplied by a model double. The Chatterbox tests use the tracked wrapper in both modes. Release images retain separate deployed wrappers. The synthetic test exercises framework compatibility without model weights, a listener or Zorin access.

The morning review selected Reverb as the first candidate for another isolated startup when measured headroom supported it. It has the smallest documented checkpoint set and a verified transcript for SHA-256 `d0d291fbc27805d585bea06b36971ceef9026698dbb0991798998cc53252093d`. An exact WAV match can use that transcript without transferring audio. A different digest needs independent speech verification. A quiet baseline can precede sudden host pressure, so sample available RAM, free swap and the existing pressure gates again immediately before starting any candidate. Use the protected `20261216-pending-audio/RESUME.md`, exact local image tags, owner checks and a fresh paired receipt. Keep the guard active through cold-to-ready startup and real speech. Each engine needs an independent transcript for its own generated speech before promotion.

Each later deployment needs its own approved release, fresh rollback receipt and caller, preview, queue, configuration and unrelated identity checks. Reverb's prior live recreation tripped the guard, and its cold startup path remains unproved. At 07:05 UTC the [temporary Zorin ingress restriction](https://github.com/davedavedavenm/zorin/blob/204c22ab380c489d31df44e598d65630aafc2c31/changelog/2026-12-18.md) denied inbound LAN IPv4 and IPv6 traffic to the three host-published speech ports and retained local and Docker access. The four live images still carry the affected packages. The host firewall table is temporary and does not persist after reboot.

## 18 December Reverb read-ahead and startup

Run [the runtime cache helper](scripts/audio_runtime_cache.py) as the exact file owner in the existing guarded diagnostic cgroup. Add `--prefetch` to its `warm` command to opt in. Use the same root, manifest or explicit files, byte budget and deadline as the synchronous invocation. When running the script by path, keep [the read-ahead helper](scripts/audio_runtime_readahead.py) beside it. For the existing Python-on-stdin launcher, bind the verified helper read-only at `/diag-read.py` in the diagnostic container.

The helper advises only missing spans already selected by the manifest or explicit files. It issues at most 64 KiB per hint, waits for each window of at most 1 MiB to become resident, and keeps the 14 MiB/s logical pacing, remaining byte budget and deadline. The per-request soft gate waits for full I/O at or below 0.5%, some I/O at or below 2% and full memory pressure at or below 0.5%. It aborts at 3% full I/O, 5% some I/O, 1% full memory pressure or under 6 GiB available RAM. `mincore` confirms residency after each window. Unfulfilled advice ends at the deadline. The isolated launcher still needs its external deadline, device limits and host UI and swap guards. Hinted bytes count selected file bytes. Kernel reads, metadata I/O and cgroup charges have their own measurements. [Linux read-ahead behaviour](https://man7.org/linux/man-pages/man2/posix_fadvise.2.html#DESCRIPTION) · [Cgroup v2 memory and I/O](https://docs.kernel.org/admin-guide/cgroup-v2.html#memory)

The 17:18–17:23 UTC exact-image diagnostic on Zorin used a half-core CPU quota, 6 GiB memory, zero candidate swap and 14 MiB/s read limits on SATA and NVMe. The Torch stage finished in 36 seconds, with 332,985,792 bytes hinted for `libtorch_cpu.so`. Both model files reached full residency in one round after 83 seconds and 1,052.71 MiB of hints. Host full I/O pressure peaked at 1.70%. Host swap-out remained at 7,263,238 pages through the test. Startup hit the diagnostic deadline during the Transformers model-source scan, before readiness or speech. The protected receipt is `20261216-pending-audio/20261217-reverb-paced-start.Zmp5At2A`. Serving, fleet, caller and preview evidence matched. The supervised wrapper restored `vm.swappiness` to 10 and read back the value after cleanup. [Transformers 5.24.0 import scan](https://github.com/huggingface/transformers/blob/v5.24.0/src/transformers/utils/import_utils.py#L2955-L2980)

At 17:27 UTC, the follow-up reached the startup barrier in 28 seconds. Its scoped source manifest checked 1,690 Transformers model files covering 39,182,336 page-rounded bytes. They were already resident and required zero additional hints. Startup exceeded the 25-second pressure-pause budget and the diagnostic stopped at 17:28 UTC. The supervised wrapper again restored the original swappiness. Both diagnostics left the serving Reverb image in place. Follow the readiness and real-speech gates before any live switch.

## 18 December Chatterbox evidence through 18:08 UTC

**Nano.** Isolated receipt `RxylKo9C` passed readiness, exact voice, OpenAPI,
empty-input HTTP 422, HTTP 200 WAV, and caller and cleanup checks. Independent
offline transcription matched all eight words of the 2.88-second sample.
Live trials `bnjFdNp8` and `YYUOSjdt` hit 5.12% full host I/O during recreation
and 5.38% during first speech after patched health passed, respectively. Both
guarded rollbacks restored the original image, preview, UI and worker health,
and the open, empty queue. Nano passed isolated speech. The live release was
never accepted.

**Turbo.** Receipt `efCtefmr` passed the joint runtime and model residency
check, then missed the readiness deadline. The shared exception text said
Nano, but the exact candidate image was Turbo. The warm retry `bI6YMnSz` needed
zero additional model bytes and passed health, voice, framework and
invalid-input HTTP 422 checks. First speech still timed out at 235 seconds
under pacing. Turbo was never switched live.

At 18:08 UTC the four original images were healthy with zero restarts on their
current containers. The temporary ingress restriction still matched its
accepted rules. Zorin had restored `vm.swappiness` to 10 and had 9,710 MiB
free swap. The latest Reverb test had stopped before readiness, and Zorin was
below the 12 GiB available-RAM requirement for OmniVoice. The first-speech
pacing draft had offline test evidence. Keep the existing admission and abort
limits. [Placement audit and private receipt references](https://github.com/davedavedavenm/infra/blob/42faba8ee84d98f389634b1c62c5e7c78d36a20b/docs/audits/2026-12-18-zorin-placement.md#supervised-security-trials).

## 18 December file-level cold-start profiling

The protected 20:55 Reverb profile recorded 69,914,624 bytes in 3,204 reads
charged to the Docker SATA device from launch to the final sample, and zero
read bytes charged to the model bind device in that interval. The host swap-out
guard stopped the disposable before readiness. The receipt
`20261216-reverb-cold-start.J32Zt0OU` under `~/epub-audio-release-backups/`
records the charged reads during runtime startup. Individual runtime file
activity and the earlier live event remain unassigned.

For the next approved isolated Nano test, take file residency snapshots after
the exact image, cache files and guard have been verified. Use the same capped
disposable and the same explicit file selection for the launch barrier,
readiness and first speech. Take a checkpoint before any warming if the run
includes a warming phase. Keep another snapshot after warming and immediately
before server launch. Compare the first-speech checkpoint only after its
bounded request returns. If a guard aborts, keep the last complete snapshot
and the cgroup counters already captured. Give recovery precedence over any
extra sample. Keep all receipts under the protected directory. Never drop
caches to create a cold baseline.

Run `snapshot` under the verified file owner inside the diagnostic namespace.
Use the existing mapped-file manifest for runtime files such as Torch and
select each pinned Nano checkpoint explicitly from the protected `RESUME.md`.
Group the files by owner if their ownership differs. For example, run the first
command at both checkpoints with `phase` set to `before-launch` and `after-ready`
and `runtime_manifest` set to the verified manifest path.

```bash
python3 scripts/audio_runtime_cache.py snapshot --seconds 5 \
  --root /usr/local/lib --manifest "$runtime_manifest" > "$receipt/runtime-$phase.json"
python3 scripts/audio_runtime_cache.py compare --snapshots \
  "$receipt/runtime-before-launch.json" "$receipt/runtime-after-ready.json" \
  > "$receipt/runtime-launch-delta.json"
```

For model snapshots use `--root /data/hf/hub` and one `--full-file` per
verified checkpoint. Keep a fresh paired [host memory receipt](#paired-memory-evidence)
and candidate `io.stat` device counters alongside each stage. Keep the
supervisor and its deadlines in force throughout profiling. The file-level
profile reads residency metadata with `mincore` and reports each selected
file's missing bytes at both checkpoints, the bytes that became resident and
the bytes that became missing. These can change independently even if the
total remains flat. A different boot, changed selection, different file
identity or partial snapshot cannot produce a delta. Residency can change
while other work runs, and the manifest covers only the selected ranges.
Use large changes to choose what to investigate under the existing guard.
Use candidate device counters for physical I/O and keep readiness, denial,
transcription and rollback as separate release gates.
[Linux mincore and ownership](https://github.com/torvalds/linux/blob/master/mm/mincore.c)
· [Cgroup v2 I/O counters](https://docs.kernel.org/admin-guide/cgroup-v2.html#io-interface-files)

At 22:29 UTC both 8 GiB swap files were active, with 9.48 GiB free and
`vm.swappiness=10`. Available RAM was 11.42 GiB. The temporary ingress
rule for 8004, 8006 and 8008 matched the accepted receipt. The four original
engine images were healthy with zero restarts. Both the UI and worker passed
health requests to Nano, Turbo and Reverb. Local health returned 200 on all
three published ports. No engine trial or service change during this readback.

### Candidate Nano I/O limits and rollback fixture

The optional [Nano I/O overlay](docker-compose.zorin-nano-io.yml) applies the
isolated probe's device limits to the candidate from container creation. It
sets 22 MiB/s reads and 6 MiB/s writes on each of Zorin's two verified backing
devices. Keep the overlay outside the normal Compose selection until a Nano
release passes its live gates. Confirm the Docker storage is still on
`/dev/sda1` and the root mount on `/dev/nvme0n1p2` before applying the limits to
their whole devices. Keep the host pressure and swap-out guards active from
before recreation. Docker daemon I/O during recreation is outside the
candidate cgroup. [Compose device limits](https://docs.docker.com/reference/compose-file/container-spec/#blkio_config)

An isolated Windows Docker fixture on Compose 5.8.1 verified both device caps
in the named candidate's cgroup. Applying the original file restored its
original memory, CPU, network and I/O configuration. A separate fixture
service kept its container identity during both operations. The fixture used
the workstation's device names and no model or production ports.

For a supervised Nano attempt, resolve both configurations and verify that
only Nano acquires the I/O settings. Use the original three Compose files and
exact rollback tag for recovery. For the candidate, append this fourth file
to those three and select the verified patched Nano tag. Confirm the actual
candidate `io.max` along with startup, caller, denial and speech checks.
After all live acceptance checks succeed, persist both the verified image
selection and this file in `COMPOSE_FILE`. If recovery is needed, restore the
original file list and selector, recreate the original image, and verify its
health, caller responses, preview, queue and unrelated container identities.

### Late 18 December Nano first-speech gate

At 22:48 UTC the exact patched Nano candidate had 343 MiB of selected Torch
pages and 1,789 MiB of selected model pages absent. Its smaller runtime
selection was resident. A fresh isolated run fit the existing warm-up
budgets, verified both file groups jointly, then passed CPU readiness,
voice availability, OpenAPI and HTTP 422 for empty input. The real first
speech reached the request deadline without returning a WAV. The soft
pacer paused and resumed the disposable 82 times. Full I/O pressure peaked
at 2.55%, with no swap-out increase, memory limit events or OOM. The final
pre-deadline sample recorded 174 MiB of additional SATA reads in 5,290 I/O
operations since the first-speech marker, with zero recorded NVMe reads in
that interval. The candidate's observed peak memory charge was 4.29 GiB
against its 6 GiB cap. These readings locate the observed I/O in the
first-speech interval on the shared Docker and cache device. They leave the
individual paths unassigned.

The original Nano kept its container identity, image, start time and restart
count. The disposable was removed, the UI and worker returned CPU health 200, the
preview hash and fleet identities matched, and the queue was unpaused and
empty. The temporary ingress rule matched its accepted receipt. At 22:58
UTC Zorin still had less than 12 GiB of available RAM, so OmniVoice remained
below its separate admission threshold. The rollback and diagnostics are in
the protected 18 December release receipts. No live engine switch followed.

The isolated first-speech trace at 23:01 found 139 MiB of successful logical
reads across 5,253 paths. Transformers accounted for about 66 MiB, followed by
SymPy, SciPy, Pandas, Torch and Numba. The candidate also mapped the large
checkpoint files for the first time during this request. `mmap` reports
virtual ranges. The cgroup counters give the device I/O for the interval and
the trace gives the file operations. Some temporary files and shared library
mappings are outside the Python source warm-up. The diagnostic stopped at its
short request deadline and removed the candidate. It exceeded the raw trace
file size gate even though the tracer's shell had set a file-size limit. The
candidate passed readiness and denial, and its result has no speech evidence.

[The selector](scripts/audio_first_speech_files.py) accepts a private `strace`
stream collected with `-f -y -s 0 -z` and a narrow file-read syscall filter. It
emits only paths to selected Python source, bytecode and package metadata
from successful reads with elided buffers. Prefer streaming directly to
`select -` so the bounded parser can discard the rest without retaining a raw
trace. It rejects over 16 MiB of input or 8,192 selected paths. In the exact
candidate namespace, `manifest` checks the resolved root, file ownership,
regular-file type and a page-rounded byte ceiling. Use the manifest with
`audio_runtime_cache.py inspect` to establish a fresh cache deficit before
warming. [strace file descriptor and string arguments](https://man7.org/linux/man-pages/man1/strace.1.html)

The combined Python and Torch selection held 4,451 files and measured about
447 MiB missing, inside the existing 550 MiB runtime allowance. The first
attempt to warm it found that the private joint warmer held an open descriptor
for each admitted input and ran out of descriptors before the server launched.
The corrected protected runner records each admitted identity, reopens one
file at a time and checks its identity before and after measuring or warming
it. It keeps the cumulative 550 MiB and 175-second runtime allowance and the
existing joint verification for the runtime and checkpoints. A local fixture
processed 256 files under a 32-descriptor process limit and rejected a
same-size inode replacement. Keep the first and same-container restart speech
checks behind the existing host and queue gates before considering promotion.

The corrected run entered the measured warm phase at 23:10 UTC. It processed
2,701 file selections and reached the Torch CPU library. The original host
guard stopped it after swap-out rose by 17 pages, before server launch, first
speech or the same-container restart. Full I/O was 0.31% at the stop and
memory full was 0.00%. The later sample establishes the system-wide swap-out
event. It cannot attribute the write to a process. The private receipt
retains the partial warm log, both swap counters, checksums and verified
cleanup. The original Nano, UI and worker, fleet, queue, preview, selectors
and ingress remained in place. Keep the release on hold until a fresh quiet
baseline and focused residency measurement admit an isolated run that passes
both speech checks with independent transcription. Prove its recovery and
caller route before a guarded production switch.

## 19 December first-speech pacing receipts

The [OmniVoice isolated run](https://github.com/davedavedavenm/zorin/blob/c86e08af00c1235cc16a8856fcc452fb6f1c8217/changelog/2026-12-19.md)
passed joint residency and the API checks. The hard guard stopped first speech
at 3.14% host full I/O pressure. Host swap-out stayed flat. The disposable was
removed and the original engine and callers remained healthy. No WAV was
accepted and the restart and live promotion gates remain open.

[The offline receipt analyzer](scripts/audio_pacing_evidence.py) reads only the
stage, pacer and optional guard-stop logs. It emits aggregate timing and
counter changes. Verify the selected files against the protected receipt
checksums before analyzing them. For OmniVoice, use the protected receipt
`20261218-omnivoice-canary.kKSoxZBo` and its actual guard marker.

```bash
python3 scripts/audio_pacing_evidence.py "$receipt/stages.log" "$receipt/pace.log" \
  --guard-stop "$receipt/omnivoice-targeted.guard-stop"
```

Compare `speech` to the first `speech-complete` marker or an earlier guard
stop. Where neither exists, the output stops at the final pacer record and
the actual phase length is unknown. Pacer and guard-stop timestamps record
whole seconds. The paused and unpaused figures use those second labels, with
bounds for the clock resolution inside the reported observation window.
Unpaused wall time includes time spent waiting for
I/O or CPU scheduling. Disk counters are whole-host device reads between the
first and last samples whose logged seconds fall entirely inside the observed
window. The analyzer omits a disk delta when counters decrease or the device
list changes. [Linux pressure accounting](https://docs.kernel.org/accounting/psi.html) · [Block statistics units](https://www.kernel.org/doc/html/latest/block/stat.html)

| Evidence | Observed seconds | Paused estimate and range, seconds | Unpaused estimate, seconds | In-window pauses | Host SATA / NVMe reads, MiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| OmniVoice guard stop `kKSoxZBo` | 178.0 | 163.0 [129.0–178.0] | 15.0 | 35 | 139.1 / 0.52 |
| Nano timeout `iOOc3SH6`, pacer end only | 242.9 | 214.9 [177.0–242.9] | 28.0 | 41 | 171.6 / 23.89 |
| Turbo timeout `bI6YMnSz`, pacer end only | 235.6 | 233.6 [197.0–235.6] | 2.0 | 36 | 153.2 / 0.26 |
| Nano successful isolated speech `RxylKo9C` | 48.6 | 1.0 [0.0–2.0] | 47.6 | 1 | 0.04 / 0.50 |

The successful Nano phase lasted 50.3 seconds and the pacer ended 1.7 seconds
before the completion marker. The compared disk samples span 1.0–177.0 seconds
from the OmniVoice speech marker and are at most two seconds apart in all four
receipts. Reverb's retained successful isolated receipt lacks a paired speech
stage marker, and its cold-start profile ended before speech.

On OmniVoice, 75 of 163 adjacent summary pairs repeated all displayed PSI
values. Twenty same-second resume-to-pause pairs repeated the displayed I/O
values. All 35 interior pauses logged full I/O below 1% and a fresh stall
delta of at least 18 ms. Turbo recorded 35 same-second resume-to-pause pairs
with unchanged displayed I/O, and the later Nano timeout recorded 18. Rounded
averages can repeat while the cumulative stall counter moves. These receipts
support measuring the pause decisions and block I/O in the same time base.
They leave worker attribution and completion time at a different pacing
policy unmeasured.

For the next approved isolated test, record monotonic timestamps for request
start, every pause and resume, and request end or guard stop. Capture both the
displayed pressure and cumulative stall delta used for each decision. Pair
candidate `io.stat` and owner-verified file residency before server start,
before first speech, and immediately after speech or at the last safe sample
on abort. Use an offline replay to distinguish repeated display values from
new stall activity. Keep the existing hard pressure, swap-out, queue and UI
guards and request deadlines. Require a material startup or capacity change
before another test, then verify speech and same-container restart separately.

### Monotonic pressure replay

[The speech I/O recorder](scripts/audio_pacing_io_evidence.py) pairs the
existing guard's full I/O PSI counters with the disposable container's
cgroup v2 read bytes and operations. The original polling interval also
includes time spent in UI checks and Docker calls. Record the actual
monotonic request start and end, the time of each PSI reading and both the
invocation and successful acknowledgement of each pause and resume.

In a future approved isolated run, use one clock and one recorder. Start
the observed first speech with the disposable confirmed running. Write
JSON lines to the protected receipt using `request_start`, `request_end` or
`guard_stop`, `pause_begin`, `pause_ack`, `resume_begin` and `resume_ack`.
Each boundary record carries a monotonic timestamp in the `ns` field.
Use `sample(verified_cgroup_path, measured_ns, host_full_total_us)` for
counter records. Keep the current hard and soft guard checks and all
startup, pressure and recovery deadlines. Collect only while the exact
cgroup exists and stop collection if the runner needs to recover.

```bash
python -B scripts/audio_pacing_io_evidence.py "$receipt/speech-io.jsonl"
python -B -m pytest -p no:cacheprovider tests/test_audio_pacing_io_evidence.py
```

The replay marks windows that overlap a control operation, reports the
delay between the host PSI and cgroup measurements, and leaves disk deltas
unavailable for missing, changed or reset counters. The fixture distinguishes
18 ms of full host stall over a 120 ms running window and over a 365 ms
window overlapping resume. Only the running window in that fixture gained
candidate reads. A real stall can include I/O charged to another cgroup.
A read-only ThinkPad check on 19 December read one device in the existing
Docker service cgroup twice, 158 ms apart. It recorded zero new read
bytes and at most 7.35 ms sample acquisition skew. A second read-only
check resolved an existing container's cgroup from its verified PID and
observed one device 151 ms apart. It recorded no new device reads and at
most 0.49 ms acquisition skew. The user login
cgroup had no readable counter file and produced no result. Each engine
still needs its own synthesized speech and restart proof.

The live Nano cgroup returned a device-only `io.stat` row for `259:0`
beside a complete row for `8:0`. The recorder skips device-only rows and
requires at least one device with both read counters. A populated row with
missing or invalid read counters invalidates the sample. If a device gains
or loses counters between samples, the I/O delta is unavailable for that
interval. The regression tests reproduce the Nano readback and cover the
failure cases. [Linux cgroup I/O format](https://docs.kernel.org/admin-guide/cgroup-v2.html#io-interface-files)

Use the selected speech-path files to narrow the next storage comparison.
The earlier Reverb profile charged about 66.7 MiB to Docker's SATA device
and zero to the NVMe model mount before readiness. Nano charged about
174 MiB in 5,290 SATA operations after speech began. On a separate host
with adequate memory, compare the exact same image and checkpoints with
the image and package layers on two measured storage paths. Keep the
checkpoint location fixed. Pair the existing file-residency checkpoints
with the recorder and inspect the touched Python modules, libraries and
checkpoints before and after the request. An intentional cache reset
would disturb workloads. Use a freshly prepared isolated environment and
report the measured starting residency. Require the same voice, usable
speech and restart under the unchanged test controls in each arm before
considering any change to Zorin storage or startup.
