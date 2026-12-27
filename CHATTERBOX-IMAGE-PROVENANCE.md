# Chatterbox image provenance on Zorin

The durable [Zorin overlay](docker-compose.zorin-audio.yml) removes the build
context and sets `pull_policy: never` for Nano and Turbo. Its fallback images
remain available for normal Compose interpolation. Compose interpolates inactive
profiles too, so required variables in the shared overlay would block unrelated
services. Before a Chatterbox release, run the opt-in preflight for each selected
engine with its explicitly approved local image ID.

An expired temporary Compose file in container metadata describes the invocation
that created that container. It does not establish the configuration for a
future recreation. Use the tracked base, normal override and Zorin overlay in
that order. Check the effective image and policy against the approved receipt
before any separately authorized deployment. A local tag can move, so compare
the full image ID as well as the tag. Keep Nano and Turbo separate because their
wrappers differ. See [the remediation record](STARLETTE-REMEDIATION.md) for the
historical candidate IDs and listening gates.

## Selected-engine preflight

```powershell
python scripts/preflight_chatterbox_image.py --service chatterbox-nano --expected-image $ApprovedNanoImageId
python scripts/preflight_chatterbox_image.py --service chatterbox-tts --expected-image $ApprovedTurboImageId
```

Run from the checkout with the same Compose environment as the intended release.
The preflight requires the selected engine's explicit variable, checks the durable
three-file merge for disabled builds and pulls, and compares the resolved local
image ID with the approved receipt. It does not check the other engine's variable.
It is opt-in and is not called by the general deploy script. General deployments
therefore remain possible without either variable. A preflight success is a
point-in-time check. Keep the approved selection unchanged through release.

## Read-only receipt

When a live read is authorized, collect only allowlisted image IDs and package
versions. The collector uses formatted Docker inspection and an interpreter
metadata query inside the running container. It does not print environment
variables, full inspection output or logs. Run it for each variant separately.
The following example assumes the operator has the approved full image ID from
the protected release receipt.

```powershell
python scripts/collect_chatterbox_receipt.py chatterbox-nano | Set-Content -Encoding UTF8 "$ReceiptDir/nano.json"
python scripts/check_chatterbox_image.py "$ReceiptDir/nano.json" --expected-image $ApprovedNanoImageId
python scripts/collect_chatterbox_receipt.py chatterbox-tts | Set-Content -Encoding UTF8 "$ReceiptDir/turbo.json"
python scripts/check_chatterbox_image.py "$ReceiptDir/turbo.json" --expected-image $ApprovedTurboImageId
```

Use an existing protected receipt directory for `$ReceiptDir`. Windows PowerShell
5.1 redirection defaults to UTF-16, so use `Set-Content -Encoding UTF8` there. Keep
receipts outside the repository. A successful check establishes the sampled
image ID and installed versions only. It does not establish a fresh Arcane
scan, registry provenance, absence of other vulnerabilities, or usable speech.
The check requires the historical patched package set and intentionally rejects
the upstream package version. A future release requires review and updated
tests before changing that baseline.

## Upgrade coverage

The existing engine workflow publishes `latest` from `chatterbox/Dockerfile`.
That source pins Chatterbox to `5de7a54aa4e5e2baadb0182dde554908b48b85c2`
and does not contain the historical security overlay. The recorded patched
`0.1.7+homelab.1` package is a local modification of that source, with Gradio
6.15.1 and the framework versions recorded in the remediation document. It is
not an upstream supported release. No tracked, published patched release is
established by the current workflow. The local tags and a historical candidate
receipt alone cannot establish current scan coverage or a reproducible published
artifact. Keep the existing release and image-build workflows unchanged until
an approved release plan supplies immutable bases, verified wheel hashes,
variant-specific wrappers, package checks and the existing speech and rollback
gates. No automatic update or scan is initiated by these checks.

Relevant upstream references include the [pinned Chatterbox project metadata](https://github.com/resemble-ai/chatterbox/blob/5de7a54aa4e5e2baadb0182dde554908b48b85c2/pyproject.toml),
the [Starlette advisory](https://github.com/Kludex/starlette/security/advisories/GHSA-86qp-5c8j-p5mr),
[Docker Compose configuration](https://docs.docker.com/reference/cli/docker/compose/config/)
and [pull policy](https://docs.docker.com/reference/compose-file/services/#pull_policy).
The pinned [Chatterbox source license](https://github.com/resemble-ai/chatterbox/blob/5de7a54aa4e5e2baadb0182dde554908b48b85c2/LICENSE)
is MIT. Verify model and voice rights separately before distribution.

## Offline checks

```powershell
python -m pytest tests/test_chatterbox_image_provenance.py tests/test_zorin_chatterbox_overlay.py -q
```

The Compose test uses an empty environment file and checks the tracked merge
without starting containers, building images or pulling them. It also checks
that an absent variable leaves unrelated profiles usable. Mocked preflight tests
cover missing selections, image mismatches and unsafe pull policies. Docker Compose with `!reset` support is required
for the merge test.

## 27 December read-only verification

On Zorin, both explicit image variables were absent. The implicit rebuild
configuration and the tracked three-file overlay each resolved to the running
image for both engines, with builds disabled and pulls set to never. This proves
the sampled configuration matches the running images. It does not prove the
fallbacks will remain stable. The scoped package check did not match the recorded
patched baseline for either engine. No fresh Arcane report was verified. No
services, builds, scans or deployments were changed.
