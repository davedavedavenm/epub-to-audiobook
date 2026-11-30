# External TTS Research & Watch Findings

> **Scope boundary:** this is the repository's dedicated external-research section. Future watcher findings must update **only this file, between the markers below**. `README.md`, `ENGINES.md`, `DECISIONS.md`, `LOW-COST-TTS.md`, implementation files, tests and settled listening verdicts must remain untouched unless Dave gives a separate explicit instruction.

<!-- TTS_WATCH_SECTION_START -->

## 27 November 2026 — Chapter results for regional narrators

On 28 November, the November OGG TTS 430k checkpoint completed the same chapter on a free T4 in FP32. It produced 7:40 of speech in 34:44 across 60 requests. Whisper aligned 1,392 of 1,401 normalized source tokens. Dates and currency were harder in the shared challenge. [Pinned weight revision](https://huggingface.co/FashionFlora/ogg-tts/tree/271d038feb9d8030f8eb4a15112787d4bfefb309) · [Chapter evidence](evaluations/new-engines/ACCENT-GPU-2026-11-27.md).

The matched 1,410-word comparison now has audio from the deployed native Australian Edge voice, a directed ZONOS3 clone on CPU and free T4, VoxCPM2 on free T4 and the November Qwen port on a Radeon 780M. ZONOS3 produced 7:53 on the T4 in 59 seconds of inference. In the original VoxCPM2 read, two recognizers independently flagged a damaged passage that a chapter-wide average concealed. The August Qwen conversion silently used only a speaker embedding until we rebuilt its companion model for the new reference encoder. [Full results, runtime revisions and limitations](evaluations/new-engines/ACCENT-GPU-2026-11-27.md).

## 27 November 2026 — GPU developments for customizable audiobook narrators

The review covers 27 September–27 November. A new runtime can change the cost of using a voice we already like. A smaller weights file, a short-utterance benchmark and a faster first word each leave chapter throughput, missed text and accent retention open.

Meta describes two user controls for Muse: choosing among hundreds of voices and describing a desired accent or speaking pace. Its research post says the generated speech tokens carry both the words and their delivery. The posts do not describe the training recipe for each accent. Studio has examples of why a chapter needs another step: Dave heard a Kitten reference drift toward American as the reading continued, and unanchored Breeze voice design changed speaker across sentences. Both suggest testing a reusable narrator reference across the complete chapter. [Muse voice controls](https://www.meta.com/blog/meta-connect-2026-everything-we-announced/) · [UK voice selection](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/) · [Meta research](https://research.meta.ai/blog/bringing-your-muse-to-life) · [local listening record](VOICES.md).

| Development | What changed | Audiobook evidence and next comparison |
|---|---|---|
| ZONOS3-Mini, November | Zyphra released Apache-2.0 weights and MIT runtimes with audio cloning, structured voice controls and accent adapters. The 800M backbone activates 100M parameters. [Release and benchmarks](https://huggingface.co/blog/Zyphra/zonos3-mini) | Dave liked the stock Imogen T4 take. Our matched test produced 74.53 s in under 16.2 s on T4, versus 72.80 s in 27.73 s on Zorin CPU. The original Imogen book route now also supports enrolled WAVs. The November chapter report above covers the directed custom reference. |
| VoxCPM2 in llama.cpp, November | The upstream model supports prompt-created voices and reference cloning. The ggml-org port is new. Its November 21 Q8 backbone is 1.57 GB plus a 2.01 GB companion file. The port documents text design and audio-only cloning, with differences from the original continuation and retry modes. Apache-2.0 weights. [Model card](https://huggingface.co/openbmb/VoxCPM2) · [port and limitations](https://github.com/ggml-org/llama.cpp/pull/32443) · [converted assets](https://huggingface.co/ggml-org/VoxCPM2-GGUF/tree/7ea3060b0878d56dc14325b24daadd18de7a943c) | Most direct test of the Muse-style workflow. Design a fictional regional narrator once, keep the preferred audio and use it as the reference for a chapter. Studio has a cached Peter audition from the original runtime. The November chapter report above records measured desktop and T4 throughput and per-passage checks. |
| Fish Drama 3, October release and November runtime | Drama 3 uses the Fish Audio Community License. ggml-org's November 20 update adds single-reference cloning from a clip and transcript, with a compatible encoder in the companion model. The published Q4_K_M backbone alone is 20.56 GB. [Fish release](https://fish.audio/blog/fish-audio-drama-3/) · [cloning implementation and evaluation](https://github.com/ggml-org/llama.cpp/pull/32586) · [published files](https://huggingface.co/ggml-org/drama-3-GGUF/tree/b11e7887a6cca16f1aa06a2555ece8ad38dad37f) | Dave liked the six-paragraph Fish/Peter take and short Cillian audition. Our original runtime also dropped a clause. A repaired 14.6-minute Cillian take required independent checks and retries. The smaller runtime has yet to reproduce that recording on our hardware; file sizes alone do not establish VRAM or speed. |
| Qwen3-TTS Base and Fish S2 Pro in llama.cpp, November | Qwen Base added transcript-conditioned reference continuation, relevant to the existing John comparison. Fish S2 Pro acquired a native port with reference audio and optional transcript. These are changes to a separate runtime for existing model families. Qwen weights use Apache-2.0; S2 Pro uses the Fish Audio Research License. [Qwen change](https://github.com/ggml-org/llama.cpp/pull/32438) · [S2 change](https://github.com/ggml-org/llama.cpp/pull/32330) · [runtime manual](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md) | Compare Qwen on the same South African reference and source as the heard Base take. The S2 Pro port would need a direct check against the locked Fish production recipe. |
| Tontaube V1.1 Flash, November 26 | A separate Apache-2.0 checkpoint. The maintainer reports 25–30× real-time single-stream GPU generation and 2–4× real time on CPU. The release supplies English Marcus only. [v1.2.0 release](https://github.com/craitech/tontaube/releases/tag/v1.2.0) · [Flash checkpoint](https://huggingface.co/TontaubeAI/TontaubeV1.1-Flash/tree/0557ad7b0be17a65ee659c460f6321662ad5d10c) | Interesting for stock Marcus speed. It adds no custom-accent route. The deployed V1.1 INT4 checkpoint has separate weights, terms and controls. |

Ming 3.0 TTS 0.5B already had a local evaluation in October. Its instruction-guided take was promising; Dave found the cloned take tinny. November's VoxMel 0.6B takes also missed the listening bar, and Kale Amy's fast stock-voice result establishes no custom-voice capability. Keep these exact verdicts when revisiting a release. [Ming runtime](https://github.com/inclusionAI/Ming-3.0-tts) · [listening decisions](DECISIONS.md) · [November measurements](STATUS.md).

For the next chapter comparison, use the same 10–15 minutes for every candidate. Check the opening, middle, and end blind against the saved reference. Verify omissions or repetitions against the source, and include encoding, failed attempts and repairs when measuring minutes of finished audio per GPU minute. The chapter report above records the first sustained trials on these ports. A regional listening verdict remains open.

## 24 November 2026 — GPU voice cloning and stock-voice releases

- **VoxMel** published 0.3B and 0.6B English/Mandarin checkpoints on 10 November. Both use a short reference recording and its transcript for zero-shot voice cloning. The Apache-2.0 checkpoints are candidates for the existing English book comparison. The repo has no VoxMel audiobook timing or listening verdict. [0.3B model card, revision 8a9b893d](https://huggingface.co/VoxDance-Lab/VoxMel-0.3B/tree/8a9b893d35bf575eda1b0380e984cb99fe333ae7) · [0.6B model card, revision 6450fc40](https://huggingface.co/VoxDance-Lab/VoxMel-0.6B/tree/6450fc40bda9c49239f7d249510cd94c9ff89672)
- **Zyphra ZONOS3-Mini** has an official NVIDIA serving path through SGLang-Omni and a WebGPU path. A matched GPU run can reuse the Imogen preset from the approved CPU recordings. The vendor throughput figures describe its own hardware and workload. [Zyphra’s 12 November release](https://huggingface.co/blog/Zyphra/zonos3-mini) · [Model card](https://huggingface.co/Zyphra/ZONOS3-Mini)
- **Kale TTS 1 Base**, published 17 November, is an Apache-2.0 desktop/GPU English model with ten designed stock voices, including the British newsreader Amy. Its model card reports quality variation across family sizes. Studio has no local audition. [Model card, revision 98f4baa0](https://huggingface.co/KaleComputer/kale-tts-1-base/tree/98f4baa0aa07d39e4e4fe8d8c2dbf86d892067f2)

## 9 November 2026 ? Early-November TTS landscape scan (open-weight & API releases since 29 October)

**Research only; no synthesis, credit use, account changes or engine/default change.**
Surveyed the Hugging Face Hub TTS model stream and upstream release channels for new models and updates between 29 October and 9 November 2026 against our active project constraints (**zero out-of-pocket cash budget**, human listening first, local CPU or free GPU/included credit routes).

### 1. New CPU & Pocket-TTS ecosystem drops (31 Oct ? 9 Nov 2026)

- **`BlueRoseLabs/Silencio-2` (released 31 Oct / 1 Nov 2026):**
  - **What it is:** A 112 MB fine-tune of Kyutai's `kyutai/pocket-tts` (18M architecture) trained to follow inline paralinguistic sound tags (`[sigh]`, `[laugh]`, `[gasp]`, `[cough]`, `[clear_throat]`) and span emotion tags (`<happy>`, `<sad>`, `<angry>`, `<fear>`, `<surprised>`, `<whisper>`) while keeping 24 kHz zero-shot voice cloning from a short reference clip.
  - **Hardware / Speed:** Runs on local CPU (~20x faster than real time on 4 CPU threads reported by upstream; supports `quantize=True` INT8 on CPU).
  - **Licence:** CC-BY-4.0 (`model.safetensors`, standalone `silencio2` inference package).
  - **Project relevance:** Directly addresses a known gap in our CPU stack (Pocket TTS has strong clarity/speed on CPU, and Dave rated Pocket 100M Bill Boerst / Caro Davy "pretty robust", but stock Pocket has no inline emotion/paralinguistic tags). Note that Silencio-2 is built on the **18M** Pocket base rather than the 100M main checkpoint, so baseline prose quality on unadorned narration must be compared against stock Pocket 100M before considering it for books.
  - **Source:** [`BlueRoseLabs/Silencio-2`](https://huggingface.co/BlueRoseLabs/Silencio-2) at commit `20930f5f6a6b` (read 9 November 2026).

- **`fdemelo/pocket-tts-fastdec-18m` (released 9 Nov 2026):**
  - **What it is:** A distilled 2.05M-parameter (8.2 MB fp32) causal convolutional + channel-pruned SEANet drop-in replacement for Pocket-TTS's Mimi decoder (`114 MMAC/s` vs `435 MMAC/s` stock), keeping the stock Flow LM, voice embeddings and Mimi encoder (so voice cloning still works). Also released in `7m` and `2m` variants.
  - **Licence:** CC-BY-4.0 (weights) / MIT (code).
  - **Project relevance:** Useful if deploying Pocket-TTS on constrained edge/Pi hardware (e.g. `khpi5`), though Zorin's i5-12400 already runs full Pocket 100M comfortably faster than real time.
  - **Source:** [`fdemelo/pocket-tts-fastdec-18m`](https://huggingface.co/fdemelo/pocket-tts-fastdec-18m) at commit `1bd84f117b78` (read 9 November 2026).

- **`ConwayResearch/Underdog-Woof` (released 5?6 Nov 2026):**
  - **What it is:** A 40.6 MB pure-NumPy CPU English TTS model with two preset voices (`Juno` and `Mira`), 402 MB peak RAM, reporting 13.8x real-time speed on a single CPU thread and 1.42% WER on the Gradium TTS Hard Cases benchmark (dates, phone numbers, prices, codes).
  - **Licence / Boundary:** Custom non-commercial (`underdog-non-commercial-1.0`), preset voices only (no zero-shot voice cloning), and the repo distributes sample WAVs/benchmarks while pointing interactive synthesis to `underdog.ai/woof`. Monitor only unless runnable weights are published.
  - **Source:** [`ConwayResearch/Underdog-Woof`](https://huggingface.co/ConwayResearch/Underdog-Woof) at commit `be7029605397` (read 9 November 2026).

- **`klein-ml/Klein-TTS-X1.5-Pro` (released 3 Nov 2026):**
  - **What it is:** A 13.1M-parameter StyleTTS2/ISTFTNet-style generator (`en`, `es`, `fr`, `it`) with 17 blendable preset voices, distilled from synthetic speech with WavLM feature loss. Ships in fp32 and a ternary (1.58-bit) + FP4 quantized variant; faster than real time on CPU.
  - **Licence / Boundary:** Apache-2.0, `lexicon_gb.json.gz` and `lexicon_us.json.gz` included. However, upstream's own benchmark table reports that `Kokoro-82M` still scores higher on UTMOS (4.52 vs 4.44) and SCOREQ (4.87 vs 4.70), and it has no zero-shot cloning. Since Kokoro is already below our current human audiobook bar, Klein-TTS-X1.5-Pro does not warrant an audition ahead of Pocket/Nano.
  - **Source:** [`klein-ml/Klein-TTS-X1.5-Pro`](https://huggingface.co/klein-ml/Klein-TTS-X1.5-Pro) at commit `25e0e73bebba` (read 9 November 2026).

- **`empero-ai/PiVo-1.4M` (released 1 Nov 2026):**
  - **What it is:** Ultra-micro 1.4M-parameter ONNX/FARGAN CPU model (16 kHz mono, 2 preset voices). Upstream explicitly notes a metallic/robotic texture on some sentences. Not an audiobook contender.
  - **Source:** [`empero-ai/PiVo-1.4M`](https://huggingface.co/empero-ai/PiVo-1.4M) at commit `515d84fc3420` (read 9 November 2026).

### 2. New & updated open-weight GPU/cloning models (late Oct ? 9 Nov 2026)

- **`Edge0/Audio8-TTS-Realistic-Air` (released 14 Oct, updated 2 Nov 2026):**
  - **What it is:** The 0.6B successor to `Audio8-TTS-Preview-0.6b` (which we rejected on 5 Sept 2026 for volume pumping and garbled speech on sentences >150 chars), trained for improved speech realism across 23 languages with a 44.1 kHz neural codec, zero-shot cloning and SGLang-Omni serving support.
  - **Licence:** Apache-2.0.
  - **Project relevance:** Worth noting only because it specifically targets the realism/prosody limitations of `Preview-0.6b`, though any future test would have to prove that the >150-character sentence degradation is actually gone before spending time on it.
  - **Source:** [`Edge0/Audio8-TTS-Realistic-Air`](https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air) at commit `23c305cc013f` (read 9 November 2026).

- **`gradium/phonon-40m-en` & `gradium/phonon-40m-multilingual` (updated 28 Oct 2026):**
  - **What it is:** Gradium followed up `phonon-31m-en` (Apache-2.0, which we tested in October) with a slightly larger **40M** English and multilingual checkpoint including `model.q4k.gguf` and `model.q8.gguf` for CPU inference.
  - **Licence:** `cc-by-nc-4.0` (unlike `phonon-31m-en`'s Apache-2.0; fine for personal homelab audiobooks).
  - **Source:** [`gradium/phonon-40m-en`](https://huggingface.co/gradium/phonon-40m-en) at commit `bc7e8ae7e543` (read 9 November 2026).

- **`openbmb/VoxCPM2` (updated 9 Nov 2026) & `maya-research/maya2-native` (updated 3 Nov 2026):**
  - **VoxCPM2:** 2B tokenizer-free diffusion-autoregressive model outputting native **48 kHz** audio with controllable voice cloning and voice design under Apache-2.0 (`openbmb/VoxCPM2` commit `7936080b4116`). Requires GPU (fits free Colab L4 / Kaggle T4).
  - **Maya 2 Native:** 1.7B Qwen3-based streaming TTS with Mimi codec, 20 voices and zero-shot cloning under Apache-2.0 (`maya-research/maya2-native` commit `87a83efdd655`), primarily focused on English + 11 Indian languages.

## 29 October 2026 — Deepgram “Two new LLMs built for voice” email assessed

**Research only; no synthesis, credit use, account changes or engine/default change.**
Read Dave's attached email screenshot and the full matching official announcement
by Ed Anuff, dated29 October. Mailbox retrieval was unavailable: MCPProxy's
discovered khpi5 email/connection surface could not resolve because upstream
tool discovery had not completed. Do not describe this as a downloaded email.

- **Think-Live** manages conversational timing/interruptions and is GA inside
  Voice Agent API; **Think-Fast** produces text/tool calls, not audio. Neither
  announcement supplies a new Cillian clone or a free local CPU TTS engine.
  Official LLM docs identify `think-fast` at `/v1/think`: Early Access is free
  but restricted to enrolled current contract customers, not unlocked by a PAYG
  key or credit balance. Think-Fast requires MIP, with requests retained for
  training/abuse monitoring. No production or manuscript experiment proposed.
- **Flux TTS expansion**: nine additional languages GA with normalization,
  32 further languages Early Access. The23 October changelog records230 new
  voices across41 additional languages and explicitly says English voices are
  unchanged. This expands foreign-language narration options; it is not evidence
  of improved English/Irish accent fidelity or Cillian cloning. No new listening
  verdict. Product-page language counts differ from the dated announcement/docs;
  do not silently merge them into a larger confirmed GA count.
- **RCS / Daily / Pipecat**: context/prosody metadata and live-agent infrastructure,
  potentially relevant to a future spoken library assistant. They do not establish
  better static-book narration or solve current word-completeness/accent gates.
- **Cost checked29 October**: Flux TTS PAYG USD0.045/1,000 input characters;
  Aura-2 USD0.030. A600,000-character book is therefore USD27 / USD18 in credits
  before retries. Existing finite credits can cover permitted use, but no new
  recurring free TTS entitlement is established by this email. The advertised
  Flux matching-credit promotion has not had its eligibility terms verified.
- **Useful separate current capability**: official Flux batch API documents
  inline IPA pronunciation controls (Early Access). A bounded future audition
  could test difficult names; this has not been rendered/heard and is not
  evidence of a fix. `expressivity` defaults0; non-default values are beta and
  explicitly increase hallucination/pronunciation-error risk. No tuning changed.

Authoritative sources read29 October2026: [matching announcement](https://deepgram.com/blog/voice-agents-that-keep-the-thread),
[LLM access/model terms](https://developers.deepgram.com/docs/llm),
[LLM models](https://developers.deepgram.com/docs/llm/models),
[dated TTS release](https://developers.deepgram.com/changelog/2026/10/23),
[RCS/acquisition announcement](https://deepgram.com/blog/daily-pipecat-deepgram),
[Flux batch API](https://developers.deepgram.com/reference/speak/v-2/audio/generate),
[pricing](https://deepgram.com/pricing).
Hosted API model IDs are service identifiers, not immutable weight commits;
no open-weight TTS licence/download was supplied by these announcements.

## Project test rubric

A discovery is not a production recommendation. It must first pass the repository's existing gates:

1. **Human listening first:** naturalness, authentic accent, proper nouns, companies, numbers/currency, stable voice and pacing, joins, and long-form comfort.
2. **Structural QA only:** ASR can detect collapse, truncation, repetition or gross mismatch; it does not grade voice quality.
3. **Selection after quality:** prefer free local CPU, then free Kaggle GPU, then the lowest measured cost that remains at or below **£2 per finished book**.
4. **No automatic paid GPU route:** local CPU is the default; Kaggle is explicitly selected per job; paid Vast/RunPod use requires separate operator authorisation.
5. **Reproducible evaluation:** use the same hard-text corpus and authentic reference voices, retain source hashes/settings, then advance from short sample → ten-minute gate → full chapter only after each listening pass.

## Current project baseline

These are context for evaluating discoveries, not new decisions:

- **Default local narrator:** Chatterbox Nano with Beatrice; measured faster than real time locally and free.
- **Opt-in CPU choices:** Pocket TTS and KittenTTS after listening tests; neither replaces Nano automatically.
- **Accepted quota-paced cloud option:** Gemini 3.1 Flash TTS with Achernar; excellent heard result, Free Tier only, passage-cached, no paid fallback.
- **Current full-precision long-form GPU leader:** Qwen3-TTS; strongest heard full-chapter consistency, but explicit/free-GPU only.
- **Highest unresolved ceiling:** Hume TADA; potentially exceptional prosody, but blocked by voice/pacing drift, openings, pronunciation and lack of long-form/control guarantees.
- **Known failed or bounded paths:** Piper and Kokoro do not meet the current quality bar; Chatterbox V3 regional voices, IndexTTS-2.5, raw NVIDIA Magpie, MOSS, VibeVoice, Higgs and several regional-label candidates remain rejected or narrowly bounded by the recorded listening evidence in `ENGINES.md` and `DECISIONS.md`.

## Consolidated research findings

### Commercial/API reference points

- The often-quoted **~$0.24/hour** Deepgram figure refers to transcription economics, not generated speech.
- Deepgram TTS is billed by input characters. Research on 12 August 2026 estimated **Aura-1 at roughly $0.69–$0.92 per finished hour** and **Aura-2 at $1.39–$1.84**, before retries. Aura's 2,000-character request cap still requires segmented, cached generation.
- Deepgram is a low-friction audition/reference route, not an open model. Manuscript data terms must be checked before unpublished/private material is sent.
- Raw rented-GPU inference can be very cheap, but setup, model downloads, persistence, retries and listening QA dominate. Marketplace price/RTF combinations are scenarios, not benchmarks. Persistent images and book-sized batches are essential.

Sources: [Deepgram pricing](https://deepgram.com/pricing), [Deepgram TTS docs](https://developers.deepgram.com/docs/text-to-speech), [Vast pricing](https://vast.ai/pricing/), [RunPod pricing](https://www.runpod.io/pricing).

### Open-model landscape already surveyed

- **Qwen3-TTS 0.6B/1.7B:** Apache-2.0, cloning/voice design and strong sustained narration; already tested and currently the full-precision long-form leader.
- **Chatterbox family:** MIT and active; Nano is the relevant CPU/cloning baseline, while Turbo/V3 require per-book audition. Generated audio includes Resemble's PerTh watermark.
- **CosyVoice 3 0.5B:** Apache-2.0, cloning and repetition-aware sampling; credible GPU challenger but not yet a heard project winner.
- **GPT-SoVITS:** MIT code and very attractive batch economics, but a complex stack whose downloaded checkpoints require their own licence review.
- **Kokoro/Kitten/Piper:** small CPU paths; useful references or opt-ins, but small/fast does not override the human audiobook-quality gate.
- **F5-TTS and Fish Speech:** technically strong, but official pretrained-weight licences block ordinary commercial audiobook use without additional permission.
- **IndexTTS-2.5:** strong controls, custom licence and a failed project listening verdict; a packaging change alone does not reopen it.
- **ZONOS/Spark/XTTS/StyleTTS2 and similar older families:** monitor only for material new checkpoints/runtime evidence that changes the existing verdict.

## One-off landscape report — 15 August 2026

### Audio8 TTS Preview 0.6B + ONNX INT4 — **tested; continuity repair only (Update 2026-09-05: rejected)**

- Apache-2.0 code and weights; zero-shot cloning; official ONNX Runtime route.
- Compact CPU evidence: roughly 586 MiB of ONNX files, with first-party Apple M2 memory measurements around 1.0–1.2 GiB for synthesis.
- The 2026-08-22 four-thread CPU gate measured RTF 2.286–2.322. Dave liked the Arthur voice, but heard drops/fades in both arms and changing pace/tone in the prepared arm. That arm was twelve independent, differently seeded calls with 200 ms joins and three forced mid-sentence boundaries; it is not a viable audiobook path.
- Dave heard the complete-sentence, fixed-seed, zero-added-silence corrective arm and called it “better.” Three exact source sentences exceed the documented 150-character recommendation. *(Update 05 September 2026: tested on continuous 456-word non-fiction chapter; Dave rejected with volume pumping and garbled speech on sentences >150 chars. Formally rejected for audiobooks).*

Sources: [runtime](https://github.com/Audio8-AI/Audio8_TTS), [weights](https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6b), [ONNX INT4](https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4).

### ZONOS2 + official GGUF / `zonos2.cpp` — **short voice pass; continuity diagnostic**

- MIT runtime and Apache-2.0 weights; native C++ pipeline, cloning, speaking-rate/emotion/repetition controls.
- Large 7.6B MoE route; Q4 measured RTF 6.562 on the short arm and 7.245 on the full arm. Peak RSS rose from 7.5 to 12.3 GiB.
- `en_gb` is a text-normalisation locale, not evidence of an authentic British voice.
- Dave called the complete first-paragraph Arthur Q4 clip “really good,” but the same-setting full call dropped 35 final words and lost the Arthur identity. A persistent-server/cached-Arthur repair restored structural coverage, but Dave still heard different voices with Arthur fading in and out; only the underlying/base voice was OK. **Decision:** close the current cloned-Arthur audiobook path. Q8 remains untested and quantisation has not been shown to cause the identity drift.

Sources: [runtime](https://github.com/Zyphra/ZONOS2), [GGUF weights](https://huggingface.co/Zyphra/ZONOS2-GGUF), [native implementation](https://github.com/Zyphra/zonos2.cpp).

### FireRedTTS3 Base — **bounded free-GPU capacity test**

- Apache-2.0 code/weights, multilingual zero-shot cloning and a useful text-normalisation frontend.
- Approximately 12.26 GB of published model files with no official safe VRAM, quantised, ONNX/GGUF, CPU or audiobook-length result.
- **Next gate:** one Kaggle T4 model-load/short-generation capacity check only; advance to the ten-minute gate solely if it fits and passes by ear.

Sources: [runtime](https://github.com/FireRedTeam/FireRedTTS3), [weights](https://huggingface.co/FireRedTeam/FireRedTTS3).

### Ruled out or deferred in that report

- **Confucius4-TTS:** legitimate Apache-2.0 August release, but too many runtime dependencies and no useful VRAM/RTF, regional-English or long-form evidence to put ahead of Qwen.
- **dots.tts:** permissive and stable, but CUDA-oriented and lacks the project-specific accent/audiobook evidence needed to displace Qwen.
- **MOSS runtime/GGUF improvements:** deployment improvements do not reverse the heard joins/pacing/expression verdict; wait for a materially different model such as MOSS 2.0.
- Catalogue labels, `en_gb` normalisation and promptable "accent" fields never count as accent-quality evidence without authentic-reference listening.

## Watch log

### 29 October 2026 — Proper Cillian/Pocket versus Cillian/Turbo CPU comparison

Dave's Pocket clone verdict is **“nice but very American.”** Cillian accent
fidelity has not passed; the robust Bill/Caro preset verdicts remain separate.
At Dave's explicit request, rendered Turbo with the identical24.8s reference WAV
and same six paragraphs/458words, CPU only. New171.48s take is alongside unchanged
Pocket152.50s at `evaluations/new-engines/output/october-2026-audition/cillian/`.

All retained words machine-checked for omissions, additions and substitutions.
Two initial tense-ending flags were repaired: a short group with another seed,
and paragraph4 as one complete59-word take after the short-group variants still
failed. No source words changed; rejected takes retained. Same pinned Turbo
code/model and stock supported sampling; gain-only output. All three bounded
CPU containers removed and product healthy; no cloud spend/default/deployment
change. Human Turbo/Cillian likeness/accent verdict pending. Versions, source
hashes, timings and limitations are in DECISIONS “same-reference Turbo CPU”.
[Official pinned conditioning/parameters](https://github.com/resemble-ai/chatterbox/blob/5de7a54aa4e5e2baadb0182dde554908b48b85c2/src/chatterbox/tts_turbo.py).

### 29 October 2026 — Pocket Cillian CPU cloning unlocked; Turbo and Deepgram restored to the same-text comparison

Dave heard the longer Pocket Bill/Caro takes: both “pretty robust”, possible CPU
winner pending Turbo. Faster Fish/Cillian is acceptable but loses accent strength,
with artefacts, changing voice and background noise. Retain that exact boundary.

Hugging Face's davedavem account was genuinely denied access to the cloning
checkpoint; khpi5 supplied no alternate working credential. Dave completed the
provider's access conditions. The pinned official October cloning weights then
downloaded, and Pocket confirmed actual cloning on CPU, same canonical Cillian
reference / temperature0.3 / four steps. Six original paragraphs/458words:
152.50s audio, all words matched without regeneration. New likeness/accent
listening verdict pending; no application/default/deployment change.

Chatterbox Turbo/Arthur control:168.90s, CPU-only isolated Zorin containers,
stock supported sampling defaults, verified exact code/model/reference. One
sentence group and the final paragraph replaced after word-check flags; all
retained groups pass. Different narrator and CPU hardware, so do not treat this
as a same-speaker or controlled speed comparison. Temporary containers removed;
live services healthy. Full provenance and rejected takes retained.

**Deepgram had been omitted from the retained table; corrected.** Official API
verified USD126.95741 existing balance in one project. New Pandora same-text
164.22s sample passes all six without regeneration.2673 input characters at
current PAYG Aura2 USD0.030/1000 = USD0.08019 estimated credit usage. Provider
balance remains unchanged immediately; billing may lag. Credit-only bounded
sample, no paid fallback. Existing credit is finite, not a monthly free grant.
At600k input characters a book is USD18 credits before retries. The heard older
Pandora result remains outstanding; new sample still needs Dave's ears.

Player: `evaluations/new-engines/output/october-2026-audition/cpu/listen.html`.
Same source text, new-vs-existing badges and paragraph controls for five cached
tracks. Full proof, versions/licences, parameters and cost dates in DECISIONS
“Pocket CPU cloning unblocked”. Free GPU spreading remains possible for matching
hardware/recipes; ordinary Kaggle T4x2 and Colab T4/L4 do not fit native Drama3's
48GB documented minimum. Earlier accepted S2Pro has separate compatible routes.
[Official Pocket model/access](https://huggingface.co/kyutai/pocket-tts),
[Deepgram pricing](https://deepgram.com/pricing),
[Deepgram balance API](https://developers.deepgram.com/reference/manage/billing/list).

### 29 October 2026 — Bill/Caro chosen; faster Fish/Cillian checked and delivered

Dave chose **Bill Boerst and Caro Davy**, rejecting the other voices in this
short-audition batch. Same-text six-paragraph CPU follow-ups are now ready:
Bill158.82s and Caro176.26s. One paragraph per voice replaced after strict ASR
flags; exact text/hash/word comparisons, full decode and browser playback/seek
verified. Longer human listening verdict pending. Other retained engines remain
in the audit, with their existing voice/take boundaries.

Dave's Firefox screenshot verifies Modal Usage limitUSD30 / net Spend limitUSD0.
No persistent volumes were created. The faster Fish experiment used the pinned
SGLang-Omni maintainer runtime and same FP8 Drama3/Cillian reference. Base-image
metadata conflicts were caught on CPU, then resolved with a clean documented
install. The native0.3/.7 sampler transfer failed completeness and is excluded.
The documented reference recipe (1.0/1.0/epsilon0.001, no top-k or seed) produced
12.726s batch4 synthesis for458 words. Four candidate takes failed strict word
checks and were replaced with passing serial counterparts from that same
recipe; the full192.341s assembly is checked, but **not yet heard/approved**.
All rejected clips retained. No production defaults/deployment changed.

Including selected replacement-call times, warm synthesis19.899s projects
**USD5.61 in credits per100k words**, before startup (~USD0.21), further retries,
I/O and any GPU wait for QA. This is a six-paragraph scenario, not a guaranteed
book cost or sustained quality pass. Experiment/build totalUSD0.72241802 metered,
**USD0 billed**; all four own apps stopped and containers empty. Full provenance,
exact versions, recipe controls, pass rates and cost boundary: DECISIONS
“Faster Fish/Cillian”. Player/offline manifest under
`evaluations/new-engines/output/october-2026-audition/selected/`.
[Official pinned serving cookbook](https://github.com/sgl-project/sglang-omni/blob/d9c3e708a613515e189134de119209f443c9ae19/docs/cookbook/fishaudio_drama3.md).

### 29 October 2026 — Zero-cash requirement; engine-retention audit and six more Pocket voices

Dave explicitly requires no out-of-pocket audiobook payment and asks that the
broader acceptable engine portfolio not be silently discarded. DECISIONS now
records this as the active constraint, superseding the historical GBP2 paid
fallback. The completed audition's temporary USD2 extra authorisation does not
become recurring cloud permission. No further API synthesis or GPU rental was
started in this follow-up; the new samples use local CPU only.

**Portfolio audit:** the latest sustained test deliberately covered Fish/Pocket
but did not reject the other October engines. Keep Phonon's full-precision Hugh
(solid/bland; ordinary text okay, Irish weak), Kitten (Saoirse's voice disliked,
engine decent; older Rosie/Jasper still accepted), and Ming's instruction-guided
storytelling (Dave: all good apart from Irish). Ming's muffled/tinny clone is a
separate verdict. Keep earlier accepted or bounded Nano/Turbo, Gemini/Achernar,
Qwen/Aiden, Fish S2 Pro/Cillian, Breeze/Cillian, Higgs/Cillian and open
CosyVoice/F5/TADA work at their recorded boundaries. Do not reopen explicit
closed rejections just because they are free.

**Pocket:** current official README/catalogue and v4.0.1 API/config were read.
The pinned public October checkpoint offers **21 English presets**; Peter was
a comparison control, not the engine's only voice. New **Bill Boerst, Stuart
Bell, Caro Davy, Alba, George and Mary** auditions use the exact 84-word opening
paragraph, full main100M model / four steps / temperature0.3 / seed42 / four CPU
threads. All six unprompted ASR transcripts match all normalized source words
without substitutions, omissions or insertions. Peter's existing checked take
is retained as a seventh control. **Dave chose Bill Boerst and Caro Davy; the
other voices from this batch were not preferred.** Short auditions only. Gain only,
192k MP3, each fully decoded and checked; no GPU cost. Both model and precomputed
embeddings are pinned to `a7056f505a4a8ca72d8b5fb1440071d6f1a35739`.
Voice-Zero sources are CC0; Alba and the VCTK voices use CC BY4.0, with source
attribution linked in the player. The fresh authenticated HEAD for the custom
October cloning weights still returns **403 / GatedRepo**; no gate bypass or
claim that any WAV can be cloned with the public preset-only model.
[Official runtime](https://github.com/kyutai-labs/pocket-tts/tree/a922b912dfa366975294afb568d815b305acde5d),
[voice sources/licences](https://huggingface.co/kyutai/tts-voices),
[gated weights/conditions](https://huggingface.co/kyutai/pocket-tts).

**Free hosted Fish is an additional candidate:** current official API docs list
`s2.1-pro-free` at **USD0**, same model quality as paid S2.1, subject to fair-use
limits. The quickstart uses it with `reference_id`; it needs no paid API credit.
This is **not Drama 3**, no whole-book free allowance has been confirmed, and
the exact Cillian result is untested. Fish requires permission for hosted voice
cloning, explicitly including celebrity voices; do not promise hosted Cillian
acceptance. No Fish key is configured in the local environment/repo. A future
free audition must explicitly select only this model, have no paid fallback,
and run word checks locally. Actual API billing units are **UTF-8 bytes**, not
literal characters: Drama3 launch USD10/million bytes until November12 17:00UTC,
then USD50/million. Earlier character-count estimates are approximate English
scenarios, not exact quotes. The consumer website's small free-minute allowance
is a different product from this free API model.
[Models](https://docs.fish.audio/developer-guide/models-pricing/models-overview),
[pricing](https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits),
[quickstart](https://docs.fish.audio/developer-guide/getting-started/quickstart),
[cloning requirements](https://docs.fish.audio/developer-guide/best-practices/voice-cloning).

**Lower-cost Drama3 serving remains unmeasured, not exhausted:** Fish's README
strongly recommends SGLang-Omni for efficiency. The serving project's cookbook,
read at main `d9c3e708a613515e189134de119209f443c9ae19` (29 October), supports
reference cloning and publishes faster H200/concurrency measurements with
different settings and pre-encoded references. It also lists a community GPTQ
`fishaudio/drama-3-int4` checkpoint (20.8 GB engine weights versus37.0 GB, not
total service memory), requiring compute capability≥8.0. At the initial research checkpoint no installation or benchmark had been made;
the subsequent measured trial is recorded above. No new human listening result
is claimed.
Before experimenting, pin its exact runtime/dependencies and checkpoint and
repeat the same passage/reference/word gate. This is a different serving runtime
from our measured native Fish3.0.0, so the native USD50–60 estimate is not proof
of Fish's minimum possible book cost.
[Fish recommendation](https://github.com/fishaudio/fish-speech/blob/541566932abbaebcb0a40e562a1f846738383f38/README.md),
[pinned serving cookbook](https://github.com/sgl-project/sglang-omni/blob/d9c3e708a613515e189134de119209f443c9ae19/docs/cookbook/fishaudio_drama3.md).

**Free compute boundaries:** Kaggle's published post retires P100 from September
15 and retains T4×2, two16GB cards; current per-account remaining quota was not
checked here. Standard Drama3 requires≥48GB FP8 and has no verified free Kaggle
route; the int4 kernel's architecture requirement also excludes T4. Older Fish
S2 Pro's split-T4/Cillian recipe is a separate existing free route. Cheaper paid
GPU listings do not satisfy zero cash and were researched without provisioning.
Modal's USD30/month Starter allowance remains an option with checkpoint/pause
across resets, but a credit counter alone cannot guarantee no overage. Its
official separate **net-spend limit** can stop chargeable work while allowing
credit-covered usage. The SDK exposes no setter for that billing control; the
signed-in Edge route passed its required live-health check, but Modal's page
is signed out. Dave clarified that he uses Firefox; no sign-in was requested
again and no billing setting was changed. The screenshot shows USD5.73 credits
and zero live apps, but does not show the net-spend control.

**CLI follow-up:** local Modal1.5.5 was older than latest stable **1.6.3, released
October27**. Read the official release notes, downloaded its PyPI wheel and
verified SHA256 `31e8952c8908740f3fbc666191fec78ff5fadecb7a48a29d40aed90b39531ffe`.
Installed and tested1.6.3 in `scratch/tts-oct29/modal-cli-1.6.3/`; existing global
tools/runtime were not upgraded. `billing --help`, `workspace --help`,
`workspace settings set --help`, `environment update --help` and public billing
namespace inspection show no supported workspace net-spend setter. New CLI
authentication works without Firefox: billing summary returns USD0 billed and
app list is empty. An earlier low-level environment-budget read did not return
and was cancelled; no value is inferred and no mutation was attempted. The
net-spend guard was unverified at that point. **Dave then supplied a Firefox
screenshot showing the persisted Workspace spend limit USD0, Usage limit USD30,
USD24.40 credit-covered usage and USD0 charges.** Credit-only compute is now
authorized for the faster Fish/Cillian benchmark; no persistent volumes because
the dashboard warns their storage charges continue after workloads stop.
[Official release notes](https://modal.com/docs/sdk/py/releases),
[exact PyPI release/provenance](https://pypi.org/project/modal/1.6.3/).
[Kaggle announcement](https://www.kaggle.com/discussions/product-announcements/735239),
[native GPU requirement](https://speech.fish.audio/install/),
[Modal net-spend controls](https://modal.com/docs/guide/budgets),
[current provider GPU listings](https://www.runpod.io/pricing).

New ignored artifact: `evaluations/new-engines/output/october-2026-audition/choices/listen.html`,
with seven Pocket players, exact text, all21 preset names, licences and a
14-row retained/closed engine audit. No production defaults/deployment changed.

### 29 October 2026 — Cillian six-paragraph repair and 14.6-minute comparison; word checks pass, listening pending

Dave requested the original six paragraphs reliably in Cillian first, then the
same continuous 10–15-minute text for Fish and Pocket four-step, every word
checked. The retained files are now **213.19 s / 458 words** (Fish/Cillian six),
**875.02 s / 1,845 words** (Fish/Cillian continuous Breakneck ch.1), and
**636.40 s / the identical 1,845 words** (Pocket/Peter/four steps). The longer
selection contains 17 complete paragraphs and none of the earlier Irish names.
These new files have structural evidence, **not yet Dave's listening verdict**.

**Authoritative sources re-read before experimentation:**
[native inference manual](https://speech.fish.audio/inference/),
[pinned Fish source](https://github.com/fishaudio/fish-speech/tree/541566932abbaebcb0a40e562a1f846738383f38),
[exact Drama 3 model revision](https://huggingface.co/fishaudio/drama-3/tree/b2b5ee998034b2975720906c815e7fb0e9f007bd),
[Modal lifecycle](https://modal.com/docs/guide/lifecycle-functions),
[Modal billing](https://modal.com/docs/guide/billing),
[current rates](https://modal.com/pricing).
The native runtime remains 3.0.0; existing image `im-HLvoYZY8BeBORDU3aYAYjC`,
BF16 residual/block-FP8 experts, H100/4 cores/64 GiB. No community wrapper or new
checkpoint was substituted. Drama 3's current Community License boundary and
model-card metadata inconsistency remain as documented below; see its
[exact licence](https://huggingface.co/fishaudio/drama-3/blob/b2b5ee998034b2975720906c815e7fb0e9f007bd/LICENSE).
Pocket remains the pinned v4.0.1 October public preset-only model documented in
the previous audition: CPU/four threads, main100M, four steps, temperature 0.3,
seed 42, Peter Yearsley. Its Cillian cloning gate remains unresolved.

**Experiment and bounded conclusion:** a same-text/reference/seed paragraph-six
diagnostic at temperature 0.3 still collapsed, so lower temperature alone is
not a fix. Full Cillian reference/transcript, top-p 0.7/top-k 30 and native
single-chunk requests were retained; source-preserving groups of complete
sentences (55-word target) were independently gated, with seed 43/44 and
smaller sentence replacements where needed. Six paragraphs passed first
(15 retained groups); the longer recording then passed (51 groups). Every
failed candidate remains on disk. Underlying collapse cause remains open;
unattended whole-book reliability remains unproven.

**Word checks:** source/audio SHA256 pairs, full-duration/finite/RMS gates,
unprompted faster-whisper-small at revision
`536b0662742c02347bc0e980a01041f333bce120`, independent base.en overlapping
crops, and focused/full medium-model checks for disputed words. All retained
source positions are covered. Spelling/compound/acronym equivalences are
explicit; primary apparent insertions/repetitions were reviewed independently.
Examples: Pocket's Marxist/Uighurs and the allegedly repeated anything/town/it
are recovered by independent medium transcription; Cillian's allegedly added
"if" before Sophie disappears in the independent opening crop. Numeric ASR
"2002" creates an extra "and" through the repository normaliser. No text was
altered to hide a missing spoken clause. Retained audio is untrimmed, with
0.18/0.50 s group/paragraph gaps and static gain only; final MP3s decode fully.

**Economics, pricing date 29 October 2026:** retained long Fish synthesis
431.78 s; all 71 candidate synthesis calls 605.26 s. At USD4.6512 per reserved
runtime-hour, extrapolated 100,000-word synthesis is USD30.24 retained-only /
USD42.38 including those candidate calls; neither includes cold starts or
other billed overhead. A practical current budget is **USD50–60 per
100,000-word book**, roughly 13 audio-hours at this sample's pace. This is a
sample extrapolation, not a book benchmark, and misses GBP2/book. Pocket uses
no cloud compute. Later batches stop their GPU before local ASR. Dave approved
up to USD2 additional compute for completing these samples; no recurring or
production GPU permission is implied. All created apps are stopped and the
final container inventory is empty.
The final per-app snapshots total **USD1.51150739** across the four October 29
apps (USD0.75506438 initial; USD0.75644301 continuation). The workspace summary
still shows USD0 billed / credits applied. These remain metering snapshots,
not a promise that a future full book will fit the remaining monthly credit.

The account summary at the balance question showed USD23.98 credits applied /
USD0 billed; the USD30 Starter allowance implied about USD6.02 remaining then,
subject to metering delay. Reports attribute USD21.67 to Higgs on Oct 6–7,
USD1.41 to Oct 28 auditions, and initially USD0.76 to the first Oct 29 run.
Do not treat remaining credits as the per-task cap or an exact immediate bill.
Hosted Drama 3 remains unauditioned here: the
[official launch offer](https://beta.fish.audio/blog/fish-audio-drama-3/) still
states USD10/million characters through November 12, USD50/million list;
600,000 characters would be USD6 / USD30 before retakes/tax, with matching
hosted voice quality unverified.

Artifacts: `scratch/tts-oct29/` (payloads, exact runners, rejected/retained WAVs,
ASR evidence, state and billing snapshots), and ignored deliverable
`evaluations/new-engines/output/october-2026-audition/reliability/listen.html`.
The player clearly labels all three NEW files, shows exact words and provides
paragraph jumps. No production implementation/deployment/default or locked
S2 Pro recipe changed.

### 29 October 2026 — Longer comparison heard and liked; Cillian short test surprisingly good

Dave listened to the delivered longer player and said **"those voices are good
too. cillian surpriisngly good."** Record this as a positive voice-quality verdict
for the Fish/Peter and Pocket four-step six-paragraph readings, and for the exact
28.75-second Fish/Cillian voice audition. It does not validate the rejected longer
Cillian attempts, establish sustained narrator identity or approve a whole book.

Recommended next sequence (proposal, not a new render/deployment): first resolve
Cillian's word fidelity on the existing six paragraphs; then advance the admitted
routes to the same continuous 10-15-minute chapter passage, measuring missing
words, joins, narrator drift, retakes and actual compute cost; only after that
listening gate move to a checkpointed whole-book pilot and app integration.
Pocket four-step is the free local CPU comparison; Fish is the higher-quality
cloud candidate. Other October candidates can remain parked at their bounded
listening verdicts. No new GPU work, production default or service change was
made while answering the next-step question.

### 28 October 2026 — Six-paragraph mixed-book comparison; Cillian references found and tested

Dave asked for a longer, ordinary passage from Breakneck/Sophie's World, the same
text for Fish and Pocket four-step, with word-drop checks, plus investigation of
the saved Cillian voice. Delivered runtime artifacts are in
`evaluations/new-engines/output/october-2026-audition/long/`; `listen.html` embeds
the media for offline use. Exact prepared text is visible in the player.

**Text:** 458 words / six paragraphs: the first three prose paragraphs from the
existing local Breakneck chapter-one fixture, then the three consecutive
"Did she believe in Fate?" / black-cat / "Superstitious" paragraphs from the
archived local Sophie's World "Fate" extraction. No invented connecting words;
book labels and paragraph numbers are not spoken. Existing numeric preparation
is used equally for both engines. No Irish lexicon keys occur, so the retained
Pocket substitutions make zero changes and both full inputs are byte-identical.
Copyrighted source text/audio remain ignored runtime artifacts, not source commits.

**Rendered comparison:** Fish Drama 3 / Peter Yearsley is about 207 s, Pocket
four-step / Peter about 148 s; both read all six paragraphs. All audio is fully
decoded; MP3s use static gain only. Retained paragraph waveforms are banked before
assembly, with 350 ms paragraph gaps and 750 ms at the change of book. The player
can move both full readings to the same paragraph despite their different pace.

**Word-level evidence:** pinned local `faster-whisper==1.2.1`, CPU/int8/two
threads, cached `Systran/faster-whisper-small`
`536b0662742c02347bc0e980a01041f333bce120`, English, beam 5, no source prompt and
no previous-text conditioning, word timestamps. Every source-word omission and
all substitutions are retained. Disputed passages receive independent base.en
18-second/overlapping-window checks and focused crops; matching source positions
are recorded, not silently rewritten or dismissed by a gross WER threshold.
Pocket's first/second/fifth paragraph flags were transcription errors: independent
crops recovered "you strain", the entire Bay Area clause, and "believed".
Fish/Peter's second paragraph really lost its final 49 words; the seed-43 native
automatic-chunk replacement has an exact normalized paragraph match. **No missing
source words remain detected in either delivered full reading.** This is a
machine completeness result, not a human naturalness or pronunciation verdict.

**Cillian:** both saved WAVs exist, decode and match their reference transcripts.
Measured today: long reference 24.8 s (older docs say 28 s), clean crop 9.5 s;
exact hashes are in DECISIONS and `reference-audit.json`. The long transcript's
"or a music" wording was corrected to the independently recognized "or piece of
music" for this isolated audition only; the locked S2 Pro fixture/recipe is not
edited. First Fish/Cillian take's opening paragraph passes word checks (28.7 s),
and that **short voice audition** is delivered with the original reference for
listening. The longer full-reference and clean-reference attempts drop substantial
text or become garbled; these are excluded from the finished full readings, kept
as rejected evidence. Changing both reference length and chunking does not prove
which factor caused a failure. No Cillian likeness/accent verdict is inferred.

**Pocket cloning boundary:** the exact cloning-weight URL, authenticated with the
working local HF token, returned HTTP 403 / GatedRepo. Official `pocket-tts`
4.0.1 explicitly refuses custom audio prompts when using the public model without
cloning; the loaded model reports false for that capability. The six-paragraph
Pocket take therefore uses Peter, not a purported Cillian clone. Gate acceptance
has not been submitted on Dave's behalf.

**Reproducibility/cost:** same pinned Fish/native model image and Pocket code /
main-model/public-weight pins as the shorter October auditions. Fish first-pass
job had a 420-second hard limit; the one repair job a 240-second limit, each H100,
four CPU cores / 64 GiB, max one container, two-second scale-down. No unbounded
reroll or new deployment. Both apps have stopped and the final container list is
empty. Initial per-app metered attribution totals about USD0.60 (billing may lag);
whole-workspace deltas are not treated as a precise task cash charge. Pocket and
all ASR checks are local CPU. No production settings changed.

Authoritative docs checked before the run:
[Fish native inference](https://speech.fish.audio/inference/),
[exact Fish schema](https://github.com/fishaudio/fish-speech/blob/541566932abbaebcb0a40e562a1f846738383f38/fish_speech/utils/schema.py),
[Pocket model/access card](https://huggingface.co/kyutai/pocket-tts),
[Pocket pinned audio-prompt API](https://github.com/kyutai-labs/pocket-tts/blob/a922b912dfa366975294afb568d815b305acde5d/pocket_tts/models/tts_model.py),
[faster-whisper API](https://github.com/SYSTRAN/faster-whisper#usage),
[small conversion/card](https://huggingface.co/Systran/faster-whisper-small).
Code/model licences and restrictions remain those already recorded in the
October provenance. The October 29 listening verdict above supersedes the
initial ear-pending status for the delivered samples; longer Cillian reliability
and chapter/book quality remain open.

### 28 October 2026 — Dave heard the follow-up: Fish repair wins; Pocket four-step names pass

These are Dave's listening verdicts on the exact labelled clips, replacing the
ear-pending state of the experiment below. No ASR score supplied a quality verdict.

| Exact take | Dave's verdict / boundary |
| --- | --- |
| Ming / Peter Yearsley reference | Still bad at Irish; a bit tinny, garbled or artefacty. Numbers and other names OK; not bad overall. |
| Ming / instruction-guided storytelling | "all good actually", except Irish pronunciation, especially Siobhan. |
| Fish / original opening + replacement ending | **"outstanding. best yet."** Exact 85.37 s assembly; its retained opening, replacement ending and full output passed completeness checks. Short voice/join pass, not whole-book approval. |
| Fish / fresh seed 43 | "great"; Dave confirms the telephone sentence is absent. |
| Fish / three complete paragraphs, seed 42 | "great"; Dave confirms the telephone sentence is present. The independently ASR-confirmed missing first-paragraph quotation remains a separate fault; do not call the entire take complete. |
| Pocket main / one step and four steps | Nice voice; Irish pronunciation bad, rest good. Both are **local CPU**, not GPU. Four steps measured 38.41 s warm generation for 63.36 s audio on the audition host; load excluded. |
| Phonon float32 Hugh | Solid voice, everything except Irish good, but less emotive than Fish. |
| Phonon float32 / temperature 0.45 | Same; bland. No heard delivery benefit from this temperature change. |
| Kitten Saoirse / contemplative | "meh...its ok", voice disliked, decent overall, no heard emotion. Do not promote the emotion tag or reject every Kitten voice from this result. |
| Pocket main / four-step pronunciation-spelling names test | **"actually good"** — the strongest heard pronunciation workaround of these pairs. |
| Ming UK George / pronunciation-spelling names test | "ok"; not the Pocket-quality result. |
| Remaining name-test arms | Rejected by ear. Do not reuse their spellings as an assumed fix for those engines. |

The bounded CPU full-passage audition carries only the exact Pocket spellings already
heard (`Siobhán → Shivawn`, `Dún Laoghaire → Doon Leery`,
`Pádraig Pearse → Pawdrig Peerse`, `Dáil Éireann → Dawl Air-inn`,
`Taoiseach → Teeshock`, `Portlaoise → Portleesh`) into the full challenging passage,
with the same main model, Peter voice, four steps, temperature 0.3 and seed 42.
It leaves numbers, Chinese names and all other narration unchanged. It rendered
in **52.95 s** on local CPU/four threads, producing **62.80 s** audio; model/voice
loading is excluded. Full decode and gross ASR completeness pass, including the
telephone clause. Source/settings, waveform/MP3 hashes and audit are retained as
`round2/pocket_100m_foursteps_full_names.*`, and the blue **JUST ADDED** card is
in the player. **Full-passage pronunciation and naturalness await Dave's ear.**
Passing the short names test does not yet approve full-narration pacing or a production lexicon.
No further cloud job, application/default change or deployment is part of this step.

### 28 October 2026 — Targeted follow-up: exercise controls and repair the Fish omission

Dave explicitly asked to improve the other engines rather than stop at the first
comparison. This is a **new audition**, not a production change. Its initial
ear-pending state is superseded by Dave's later verdicts above. The player and exact per-take inputs/settings are
retained in `evaluations/new-engines/output/october-2026-audition/refinements.html`;
the original eight takes remain separately available. All full-passage arms keep
the original proper-name spelling and prepared numbers. MP3s use static gain only.

- **Phonon 31M / Hugh:** Q8 baseline versus float32 at the same temperature 0.3
  and seed, then a separate float32 temperature-0.45 arm. These distinguish weight
  precision from a delivery change. Same pinned runtime/model/catalog as round one.
- **Pocket 4 / Peter Yearsley:** the original small 18M model versus the main
  October **100M** model at temperature 0.3, seed 42 and one decoder step; then
  the main model at four steps. Upstream documents that more sampler steps can
  improve quality at greater compute cost. The main model's public non-cloning
  weights are pinned by the official config to
  `kyutai/pocket-tts-without-voice-cloning` revision
  `a7056f505a4a8ca72d8b5fb1440071d6f1a35739`, path
  `languages/english_2026-10/model.safetensors`; the existing Peter preset is used.
  No gate or custom-voice permission was bypassed.
- **KittenTTS 2 / Saoirse:** same expressive preset (0.9/0.9/top-k 50), packed
  lossless weights and best-quality default decoder; the only full-passage input
  change is its recognised leading `[contemplative]` direction. Upstream calls
  expression conditioning beta; a direction is not a quality guarantee.
- **Ming 3:** native TTS cloning from the same Peter Yearsley/Edmund reference
  used by Fish, plus a separate FREEFORM arm requesting clear, warm British
  English storytelling, natural pace and restrained emotion. Freeform uses no
  reference or IP voice, as upstream requires. Both keep CFG 2, sigma 0.25,
  temperature 0, seed 1895, bf16 and native semantic splitting. Their full-passage
  gross-omission checks pass; Dave's later clarity/accent verdicts are above.
  The baseline WAV/192k MP3 have identical 95% energy rolloff (1270.46 Hz) and
  effectively identical energy above 4 kHz (2.163%/2.165%). This does not measure
  perceived clarity; it gives no evidence of a large MP3 low-pass defect. A
  lossless, identically gain-matched control is included for listening.
- **Name-only tests:** raw versus exact Irish glossary substitutions for Phonon,
  Pocket, Kitten and Ming, with `Siobhán → Shivawn` as an explicitly unapproved
  hypothesis. These are short, within-engine same-voice/settings/seed A/Bs. Both
  payloads are shown. No app lexicon or Chinese-name spelling changed; the older
  Chatterbox/raw-name decision is not silently reversed. ASR does not judge these
  pronunciation pairs.

**Fish fault investigation, not a hidden reroll:** changing only the full take's
seed to 43 still loses "Then the telephone rang" in two ASR views. Three
independently generated complete paragraphs at seed 42 (`single_chunk=True`,
`max_new_tokens=0`, official 2048-frame single-chunk default, 0.7/0.7 sampling)
recover that sentence in paragraph 3, but paragraph 1 loses its quotation. Both
failed strategies remain labelled in the player. Automatic generation is still
not production-safe merely because the voice sounds good.

**Bounded repair delivered for listening:** retain the original first two
paragraphs, cut at **52.4 s inside measured silence** after "last word", and
append the newly generated complete final paragraph. No speech crossfade, EQ or
compression. Result **85.37 s**; the retained opening, replacement ending and
assembled full passage pass the gross completeness check, including explicit
recognition of "Then the telephone rang". The paragraph join and voice continuity
were subsequently accepted by Dave ("outstanding. best yet."). This demonstrates a bank/replace-paragraph repair;
it is not an implemented automatic whole-book QA/retry system.

**ASR discipline:** whole-clip ASR initially skipped the same final-paragraph
word run in float32 Phonon and four-step Pocket. Independent shifted-window crops
transcribed the entire flagged run in both, so those flags were cleared with the
original transcripts/audits retained. Fish's seed-43 telephone omission and the
single-paragraph first quotation failure remain flagged after independent crops.

**Operations/cost:** reused the completed Modal images; one bounded Ming function
(480 s, max one container, no retries) and one Fish function (540 s, max one
container, no generator retries). Both completed and are stopped; container list
is empty. Initial per-app metered reports total about **USD0.30**, not a final
cash charge. All CPU work uses four threads per engine; generation is sequential
within each engine. No service, offered voice, app parameter, book or deployment
changed.

Official controls read before this experiment (same exact code pins as round one):
[Phonon Python API](https://github.com/gradium-ai/xn-ptts/blob/e851445158f07061f063e3edff0080f9426c0da2/ptts-pyo3/README.md),
[Pocket model API](https://github.com/kyutai-labs/pocket-tts/blob/a922b912dfa366975294afb568d815b305acde5d/pocket_tts/models/tts_model.py),
[Kitten expression](https://github.com/KittenML/KittenTTS/blob/b9517e3050adced306219f8bea5f117d87ecfaa7/docs/voices-and-expression.md),
[Kitten API](https://github.com/KittenML/KittenTTS/blob/b9517e3050adced306219f8bea5f117d87ecfaa7/docs/api.md),
[Ming task contract](https://github.com/inclusionAI/Ming-3.0-tts/blob/9332fb9443325d4726ce02cefd4ec1c211df4079/cookbooks/instruction_en.md),
[Fish inference](https://speech.fish.audio/inference/),
[Fish request schema](https://github.com/fishaudio/fish-speech/blob/541566932abbaebcb0a40e562a1f846738383f38/fish_speech/utils/schema.py).
Licences/use restrictions are unchanged from the first-round provenance above
and landscape entry below; this experiment grants no additional rights.

### 28 October 2026 — Eight challenging-passage auditions delivered — **Fish Drama 3 wins by ear; confirmed missing clause remains a hard fault**

Dave requested samples from all five primary candidates, specifically requiring
upstream guidance on temperature, tone and chunking. The original 147-word scene
was prepared to 1081 characters with spoken numbers/currency, an explicit ordinal
date and clock reading, and original proper-name spelling. The player displays
that exact prepared wording beside the clips. All eight original WAVs and
gain-only 192 kbps MP3s decode fully; source hashes, runtime settings, ASR reports
and a standalone `listen.html` are retained under the ignored runtime directory
`evaluations/new-engines/output/october-2026-audition/`. No deployment changed.

| Arm | Audio | Measured synthesis call / elapsed | Settings |
| --- | ---: | ---: | --- |
| Phonon 31M Hugh / Bryony | 68.72 / 64.96 s | 7.33 / 7.66 s, warm calls | `ptts==0.5.0`, Q8, CPU four threads, temperature 0.3, upstream seed 4242424242424242; official UK presets |
| KittenTTS 2 Rosie / Saoirse | 81.13 / 85.90 s | 565.59 / 534.15 s, warm calls | `kittenml==0.9.7`, lossless packed weights, CPU four threads, default decoder; stable 0.8/0.8 versus expressive 0.9/0.9 temperature/top-p, seed 42 |
| Pocket 18M base / reward-tuned, Peter | 61.52 / 61.44 s | 17.05 / 16.94 s, includes load/state | `pocket-tts==4.0.1`, explicit `english_18m_2026-10` / `english_18m_refl_2026-10`, checkpoint temperature 0.3, seed 42 |
| Ming 3 UK George | 71.40 s | 145.07 s, includes load | Official `IP` mode, CFG 2, sigma 0.25, temperature 0, seed 1895; native semantic splitting; Modal A10G (billing resource confirms fallback from requested L4) |
| Fish Drama 3 Edmund / Peter reference | 82.52 s | 243.67 s, includes load/warm-up | Official native runtime, H100, BF16 + block-FP8, temperature 0.7/top-p 0.7/top-k 30, seed 42; native automatic chunks |

These timing columns have different boundaries as labelled; they are not a
controlled speed ranking. In particular, the Kitten reference PyTorch CPU route
is the documented demo path, not a measurement of its beta C++ implementation.
GPU images/checkpoint imports were checked on CPU before allocation. All created
Modal apps are stopped and the final container listing is empty.

**Provenance:** code pins: Phonon v0.5.0 `e851445`; Pocket v4.0.1 `a922b91`;
Kitten `b9517e3050adced306219f8bea5f117d87ecfaa7`; Ming
`9332fb9443325d4726ce02cefd4ec1c211df4079`; Fish
`541566932abbaebcb0a40e562a1f846738383f38`. Exact inspected model/catalog
snapshots are retained in `models.json`; package freezes and downloaded runtime
sources remain in `scratch/tts-oct28/`. Native parameter guidance came from
Phonon's Python binding README/type stubs, Pocket's checkpoint configs, Kitten's
API/expression docs and checkpoint presets, Ming's task cookbook plus `infer.py`,
and Fish's native inference guide/schema/model manager. These are separate
runtime contracts. Fish `chunk_length` is ignored by Drama 3, and SGLang's
temperature/top-p defaults were not used in the native arm.

**Dave's ear, in order:** the clips heard initially were all bad on names,
particularly Siobhan, and otherwise "ok", "not bad...not great". Ming then
sounded muffled, with better handling of some non-Irish names. Fish was
"standout winner so far" / "outstanding". Do not extend the initial verdict to
the later Fish arm, or interpret ASR scores as contradicting these judgements.

**Structural fault kept visible:** Fish's ASR flags the missing four-word clause
"Then the telephone rang", around 1:11-1:15. An independent 69-77 s crop also
did not transcribe it, and Dave confirmed "The clause is missing or replaced by
a sound". Fish is the short voice-quality winner, not a completeness or
full-book pass. No rerolls were substituted to hide this first-take failure.
The other seven clips have no gross dropped-run/tail flags after splitting
Whisper's attached `0.75mm` spelling for alignment; original ASR reports remain.
Their roughly 0.87-0.89 word coverage still includes substantial name mismatches.

**Setup incident:** the current Fish dependency set pulled TensorBoard 2.21,
whose generated protobuf code needs runtime 6.31.1, while Fish overrides protobuf
to below 6. This import failed on the CPU image builder. Published
`tensorboard==2.20.0` removes that version conflict; its wheel was inspected before
pinning. The import check was moved before the large checkpoint download. No GPU
was allocated for the failed build. The failed filesystem image could not be used
as a build parent, so the successful dependency layer was reused; the corrected
model layer is cached. First-party package/protobuf evidence:
[TensorBoard release](https://pypi.org/project/tensorboard/2.20.0/),
[protobuf cross-version guarantee](https://protobuf.dev/support/cross-version-runtime-guarantee/).

**Cloud economics, checked October 28 — measurements versus extrapolations:**

- Fish's native log shows the real request from 07:38:33.786 (seed 42) to
  07:39:16.433 (final codec-decode start): **42.647 s for 82.524 s audio**, warm
  RTF about **0.52**. The H100 was reserved with 64 GiB CPU memory / four CPU
  cores; today's rates total approximately **USD4.65/runtime-hour** (GPU 3.95,
  memory 0.512, CPU 0.1892). This gives **about USD2.40/audio-hour** as a
  short-clip warm extrapolation, excluding final decoding, startup, retries, QA,
  idle and long-context scaling. **Not a measured finished-book price.** A
  ten-audio-hour scenario is about USD24 before those extras, not a GBP2 book.
  Older Higgs Modal totals of USD1.91-3.01/audio-hour remain a different,
  book-measured boundary; this short result does not prove Drama is cheaper.
- Modal's per-app report currently attributes about **USD0.37** to this cold
  Drama audition and about **USD0.06** to Ming. The workspace summary increased
  by about **USD0.68** at the intermediate snapshot, then **USD0.58** at the
  final check, with **USD0 billed**. These reports can lag/change and are
  different accounting views; do not equate their
  difference to a finished-book cost or a guaranteed final cash total.
  [Modal pricing](https://modal.com/pricing).
- Fish's official October 13 launch post quotes the hosted **Drama 3 API at
  USD10/million characters until November 12**, versus **USD50/million list**:
  600,000 characters would be **USD6 during the offer / USD30 at list**, before
  directions, retries or tax. This could beat the current self-hosted warm
  projection for ordinary English, but **the hosted path and matching voice have
  not been auditioned here**. A limited-time offer is not a permanent cost
  reduction. [Official launch and pricing](https://beta.fish.audio/blog/fish-audio-drama-3/).

**Hugging Face access check (no credentials displayed):** a working local token
authenticates successfully, but Phonon 40M config access returns HTTP 403 because
that account has not been granted the model's gated access. No token was found
in khpi5's environment or standard Hugging Face token locations. This is not
evidence that no alternate service-specific secret exists. Pocket's documented
non-cloning weights/preset route worked; no model gate was bypassed. The current
Drama 3 card lists no hosted Inference Provider, so a working Hub token alone is
not a serverless Drama endpoint. Voxtral was not called: no local Mistral API key
is configured. Ollama speech is the same Phonon family on macOS, not a separate
Windows/Linux audition. [Drama model/provider status](https://huggingface.co/fishaudio/drama-3),
[HF inference billing](https://huggingface.co/docs/inference-providers/pricing).

### 28 October 2026 — Landscape refresh — **three CPU audition priorities; research only**

Checked current official READMEs, model cards, releases and runtime docs against
`DECISIONS.md`, the October `STATUS.md` entries, engine/voice history and the
actual adapters at local HEAD `69ab077`. **No synthesis, downloads of model
weights, GPU sessions, dependency upgrades or deployment changes were made.**
The older baseline and historical findings above are not the latest production
verdict: the October decisions record Higgs 3 as the preferred new-book Cillian
path and the completed Armed Struggle delivery. Nothing in this survey reverses
a listening verdict or changes a default.

**Evidence boundary:** availability and documented capabilities below are checked;
quality, authentic UK/Irish delivery, Zorin throughput, sustained narrator identity
and finished-book cost are **unverified for every new model**. Vendor benchmarks
are not our measurements. Revisions below identify the inspected upstream state;
no downloaded checkpoint bytes were independently hashed. Where runtime source is
only inspected on `main`, an immutable runtime pin remains required before an
experiment. No community wrapper has been installed or promoted as official.

**1. Gradium Phonon — TEST FIRST, free local CPU candidate.**

- October 20 release: `gradium/phonon-31m-en` and `gradium/phonon-40m-en`.
  The 31M card excludes the audio tokenizer from its count; its Q8 file is
  64.5 MB, which is a weight-file size, not total RAM. English 31M weights are
  Apache-2.0; 40M weights are CC BY-NC 4.0 and gated. The runtime is MIT OR
  Apache-2.0. The separate official voice catalogue explicitly includes UK
  English presets; this is availability evidence, not accent approval.
- Official `gradium-ai/xn-ptts` runtime release **v0.5.0**, commit `e851445`
  (October 27); inspected 31M model snapshot **`92741c5`**. The runtime's
  documented CPU server has OpenAI-compatible speech/voice endpoints and
  amd64/arm64 Docker images. Relevant example configuration: language `en`,
  quantisation `q8`; model and voice catalogue must be pinned independently.
  The launch material separates the local preset model from API cloning/design.
- Bounded next test: audition two official UK presets on the hard-text passage,
  using the documented runtime normalizer, then compare the 31M/40M variants
  before considering any app adapter. No measured local speed or book verdict yet.
- First-party: [release announcement](https://gradium.ai/blog/release-phonon-open-weight),
  [31M card](https://huggingface.co/gradium/phonon-31m-en),
  [voice catalogue](https://huggingface.co/gradium/phonon-voices),
  [runtime releases](https://github.com/gradium-ai/xn-ptts/releases),
  [server documentation](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-openai-server/README.md).

**2. KittenTTS 2 — TEST, materially different from our accepted 0.8 voices.**

- Our adapter pins the `kittentts-0.8.1` wheel and mini-0.8 weights. The new
  `KittenML/kitten-tts-2` is a 1.7B speech-language model with 115 presets,
  reference cloning and beta expression controls. Official CPU paths include
  Python and KittenML's own `kitten-tts-2-cpp` llama.cpp fork; the latter is beta,
  not a generic upstream llama.cpp compatibility guarantee.
- Current official package **`kittenml==0.9.7`** (October 27); inspected model
  snapshot **`c93cb7c271baa51d9ae8204d5277988906f235a2`**. Code is Apache-2.0;
  weights use the separate **Stellon Labs Community License**, with conditions
  and attribution requirements, not the legacy ONNX weights' licence.
- Important defaults/limits: the default lossless packed weights are about 1 GB;
  the advertised 492 MB `emb4` option quantises embeddings and trades quality.
  Long text is sentence-chunked automatically: upstream explicitly warns that
  whole-script single-pass generation can truncate/repeat. Streaming yields raw
  chunks with rougher joins than the processed `generate` output.
- Bounded next test: retained Rosie/Jasper presets plus a documented reference
  clone, using lossless weights and the offline joined API. Compare against our
  exact accepted 0.8 preview; realtime CPU claims need measurement on Zorin.
- First-party: [README](https://github.com/KittenML/KittenTTS),
  [current package/release history](https://pypi.org/project/kittenml/),
  [model card and licence boundary](https://huggingface.co/KittenML/kitten-tts-2),
  [maintainer README with runtime/long-text details](https://raw.githubusercontent.com/KittenML/KittenTTS/main/README.md).

**3. Pocket TTS 4 — TEST, parallel audition rather than a blind upgrade.**

- Repo pin: **2.1.0**. Official **v4.0.0** (October 20) adds English models
  with **18.2M, 6.9M and 1.9M parameters including the decoder**, each with a
  reward-fine-tuned variant; the 1.9M pair is experimental. **v4.0.1**
  (`a922b91`, October 21) fixes small-model pronunciation and changes the default
  English model to `english_2026-10`. A package-only upgrade therefore changes
  the model behind our no-argument `TTSModel.load_model()` call.
- MIT code; the official `kyutai/pocket-tts` weights card lists CC-BY-4.0 and
  access/use conditions. Pin the chosen checkpoint and its terms, not only the
  package. Documented model selectors include `english_18m_2026-10` and
  `english_18m_refl_2026-10`; smaller/faster is not a listening result.
- Bounded next test: Peter Yearsley on the 18M base and reward-tuned versions,
  against the retained 2.1 result. Keep our accepted sentence packing fixed;
  assess complete endings, joins and identity before testing a longer passage.
- First-party: [release notes](https://github.com/kyutai-labs/pocket-tts/releases),
  [README](https://github.com/kyutai-labs/pocket-tts),
  [October announcement](https://kyutai.org/blog/2026-10-20-pocket-tts-small/),
  [weights/terms](https://huggingface.co/kyutai/pocket-tts).

**4. Ming 3.0 TTS — WATCH / bounded GPU audition candidate.**

- October release `inclusionAI/Ming-3.0-tts-0.5B`, inspected snapshot
  **`7247f4c94a5b2e987404ed28a5cfec41b1a4ca61`**; MIT. Documents cloning,
  five built-in English voices, voice design, delivery controls and seven
  languages. The separate model called `tiny` is **7.9B total / 1.3B active**,
  not a smaller CPU model.
- The official 0.5B path was tested upstream on H800/H20 with CUDA 12.4;
  flash-attn is optional with SDPA fallback. Text normalization uses FST grammars
  (`pynini==2.1.6`) and has an explicit bypass. Modes impose different input and
  control combinations; do not transfer `tiny` defaults to 0.5B. Code inspected
  on `main`; exact runtime pin and small-GPU fit remain open.
- Interesting for names/numbers and expression, but neither model size nor
  vendor pronunciation benchmarks establish affordable book rendering or Irish
  quality. Next test would be a capacity check plus one short native-voice arm
  on explicitly selected existing/free GPU capacity, not a production render.
- First-party: [model card](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B),
  [runtime and task cookbook](https://github.com/inclusionAI/Ming-3.0-tts).

**5. Fish Drama 3 — WATCH, substantial long-form feature change but heavy.**

- `fishaudio/drama-3`, inspected snapshot **`b2b5ee9`**: 35B total / 3B active
  MoE, up to 16 speakers, automatic long-text chunking and continuation/editing.
  This is a different checkpoint from our locked S2 Pro recipe.
- The model-linked SGLang-Omni cookbook documents **37.0 GB weight memory**,
  or **20.8 GB** for its linked INT4 path, before other runtime needs. Published
  serving measurements are H200-based. INT4 weight size does not prove a fit on
  a 24 GB L4. Code inspected on current docs/main, not installed or pinned here.
  Cookbook defaults are temperature 1.0 / top_p 0.9, with **no main-token top_k
  cap**; its performance-table top_k=30 is not the documented serving default.
- **Upstream licence inconsistency:** the card metadata says research licence,
  but its licence section and actual LICENSE say Fish Audio Community License
  v1.0 (October 13). Record that discrepancy rather than calling it Apache or
  unrestricted commercial software. S2 Pro is still separately research-licensed.
  No cheap whole-book route or listening verdict established.
- First-party: [card](https://huggingface.co/fishaudio/drama-3),
  [actual licence](https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE),
  [maintainer runtime cookbook](https://sgl-project.github.io/sglang-omni/cookbook/fishaudio_drama3.html),
  [Fish documentation](https://speech.fish.audio/).

**Other changes / filters (official sources checked October 28):**

- **Voxtral TTS 3:** October 20 API release, `voxtral-mini-tts-3`, with
  pronunciation controls. Official launch pricing is **USD13/1M characters**
  (checked 2026-10-28), so 600,000 characters cost **USD7.80 before retries**.
  This is a paid API reference point, not an established route within our
  GBP2/book ceiling. Do not confuse it with downloadable March
  `Voxtral-4B-TTS-2603` weights. [Launch/pricing](https://mistral.ai/news/voxtral-3/),
  [voice-agent pronunciation contract](https://docs.mistral.ai/studio/audio/voice-agents/configuration).
- **Ollama speech:** official October 24 launch includes Phonon and an
  OpenAI-compatible speech API, but **macOS only** today; Linux/Windows are
  described as coming soon. This does not make the existing Zorin Ollama a
  supported TTS backend. Gradium's own CPU runtime is a separate available path.
  [Official announcement](https://registry.ollama.com/blog/speech-models).
- **Supertonic:** maintainer archive says development/support ended, repo
  archived September 9, Voice Builder ended August 31. Older watch entries
  listing it as a promising next integration omit that maintenance change.
  The archived code/weights retain their respective licences; archive status
  is a maintenance fact, not a quality rejection.
  [Official archive](https://github.com/supertone-oss-archive/supertonic).
- **Existing leaders:** Qwen's official README still presents the 0.6B/1.7B
  Qwen3 series; Hume's TADA update section still lists its March optimizations.
  Those pages did not establish a new October model that changes our verdicts.
  This is a scoped documentation check, not proof that no upstream activity
  exists. [Qwen](https://github.com/QwenLM/Qwen3-TTS),
  [TADA](https://github.com/HumeAI/tada).

**Suggested next work, not executed:** short CPU auditions in order Phonon,
KittenTTS 2, Pocket 4; only a heard short-pass winner earns the ten-minute and
full-chapter gates. Keep the existing default and production recipes while
these candidates are unverified. New voice IDs must still satisfy cached,
playable preview requirements before being offered.

### 06 October 2026 - Colab lane VMs now last ~1 hour - **platform change; render design adapted**
- 3 of 3 lane VMs created through `google-colab-cli` were pruned by Colab 60-61 min after creation (history events `session_terminated reason=pruned`; the keep-alive RPC still answered 200). In September the same setup ran 24 h. No vendor notice found; the CLI's bundled docs still describe only a 24 h cap. Consequence: chunk checkpointing + automatic VM relaunch (OPERATIONS runbook). Re-check if Colab changes policy; if VMs live long again the checkpoints are harmless overhead.

### 05 October 2026 — Higgs TTS 3 on Colab L4 — **WORKS; emotion-tagged quote "awesome"; candidate for dramatic passages**
- Reopened the 2026-09-20 closure (T4 fp16 collapsed): Colab L4 runs it cleanly. Working recipe in `scripts/higgs3_colab_l4.py` (py3.12 venv, vllm/vllm-omni 0.30.0 from PyPI, TRITON_ATTN, bf16). RTF 1.2–1.9; ~1.8 units.
- Dave: A–C (plain paragraph, plain quote, sadness+slow) all "perfectly decent"; D (`<|emotion:anger|>`) "super super emotive". Open: ASR check, full-chapter long-form drift, Boson consent-clause review for the Cillian clone. Colab also lists A100/G4 as eligible on this plan (H100 not).

### 02 October 2026 — edge0 streaming MoE LLM inference framework — **watch; NOT suitable today (no Linux/CPU path); re-check when the unified framework ships (roadmap Q4 2026)**

- **What it is (not TTS):** open-source (Apache-2.0) streaming MoE **LLM** inference framework from Edge0-AI, first release 2026-09-08; technical report arXiv:2609.18063 (2026-09-16). Recipe: SSD expert offload (peak memory bounded by the *active* expert set, not parameter count) + Recover-LoRA (frozen int4 base, distilled adapters recover most quantisation loss) + trained prerouter (one-step-ahead expert prefetch, up to +59% decode). Two preview tiers bundled with trained adapters: `Edge0-35B-A3B` (Qwen3.6-35B-A3B base; ~23 GB disk, ~2.9 GiB active RAM, vendor 15–28 tok/s decode) and `Edge0-8B-A1B` (Ling 3.0 base; ~4.2 GB disk, ~1.0 GiB active, vendor 24–45 tok/s). **All benchmark/quality numbers are vendor-reported and unverified by us** (self-run OpenCompass: −3.9 pts avg vs fp16 base for 35B, −2.8 for 8B).
- **Why investigated:** candidate local LLM backend for the app's OpenAI-compatible consumers — `LLM_API_BASE_URL` metadata/chapter classification (`webapp/llm_metadata.py`), the opt-in Jev disambiguation layer (`webapp/jevspeak.py`), and PLAN-V6's future AI library curator. Capability would be adequate and our LLM load is tiny; the blocker is purely platform.
- **Decisive blocker — no Linux support at all** (deploy host is Zorin, i5-12400 / 31 GB, no dGPU): the Python framework is **macOS + Apple Silicon only** (MLX backend; CUDA is a reserved roadmap slot); Windows is a C++/Vulkan **desktop app** open-sourced only 2026-09-30; macOS/iOS/Android engines fill out the rest. Every current path excludes Zorin.
- **Windows route is a dead-end anyway:** the engine serves an OpenAI-compatible API **loopback-only** (`127.0.0.1:<port>/v1/chat/completions`), so the Zorin-hosted webapp cannot point `LLM_API_BASE_URL` at it over the LAN. The roadmap CUDA backend would not help Zorin either (no NVIDIA GPU).
- **Maturity caveats:** 3 weeks old at review (92 commits, 2.3k stars), "preview" checkpoints, unsigned installer, benchmarks from a single vendor reference machine (i7-14700K + RX 9070, 48 GB).
- **If a local LLM on Zorin is ever wanted:** the Windows engine is just pinned upstream llama.cpp + 8 patches — plain llama.cpp with MoE expert offload (`-ot "exps=CPU"`) is the mature same-idea route on existing hardware, and the edge0 **models are open HF checkpoints** runnable without the edge0 runtime.
- **Re-evaluation trigger:** Q4 2026 roadmap ships the unified cross-platform inference framework (one access layer; runtime auto-adapting across iOS/macOS/Android/Windows/Python) and the CUDA backend. Re-check only if a **Linux/CPU-capable** path lands — then the 35B-at-~2.9 GiB profile becomes relevant for a local curator on Zorin.
- First-party links: [repo](https://github.com/Edge0-AI/Edge0), [technical report](https://arxiv.org/abs/2609.18063), [35B model card](https://huggingface.co/Edge0/Edge0-35B-A3B-preview), [8B model card](https://huggingface.co/Edge0/Edge0-8B-A1B-preview), [Windows README](https://github.com/Edge0-AI/Edge0/blob/b6eedb9af938d10d9ebae3116aa0a3469b8ac27e/scripts/package/windows/README.md).

### 26 September 2026 — Assembly blocked at ABS swap step — **10/10 gated PASS; M4B built; ABS untouched; alert sent, schedule disabled**
- **Conclusion harvested 01:24** (lane `render2` finished its scope; both lanes probe `DEAD 0` = runner exited with 0 chapters remaining — no VM reclaim, no recovery needed). `pull_and_gate_book.py --once` gated it: **10/10 PASS**, word ratios **0.9846–0.9944** (ch8 132.9 min / conclusion 124.7 min).
- **`assemble_armed_struggle_m4b.py` failed at the swap step** — `TypeError`: it assumed the old chapter map lives in `audioFiles[0]` as a JSON string. Live reality (read-only sqlite probes): chapters live in the **`books.chapters`** column, and item `7039379c` holds **12 audio files** — the old 4.05 h `Armed Struggle.m4b` (3 embedded chapters: Preface/One/Two; Dave's progress 11,130.18 s = 39.92% into "Two New States", last update 2026-09-19, so not mid-listen) **plus 11 old per-chapter mp3s** (`08 - Preface.mp3` … `18 - Afterword.mp3`, ~15.7 h, on disk since 30 Aug / 19 Sep, remnants of an earlier full-book render). The swap as written moves only the m4b out — leaving the 11 mp3s beside the new file = the monster-item case the script's own docstring warns about. Also `18 - Afterword.mp3` has **no counterpart in the new 10-section render**, so its fate is a content decision, not an automation one. **No writes occurred** — the exception hit before scp/mv/UPDATE; ABS and Dave's position untouched. New 16.37 h chaptered M4B (1,017,790,689 B) built locally in `evaluations/new-engines/output/`.
- **Failure alert sent 01:41 (ok:true) and the `as-delivery-watch` schedule disabled** per the pass's terminal-failure branch. **Next:** Dave decides the fate of the 11 old mp3s (keep Afterword audio? move all out as `_SUPERSEDED`?), fix the swap step (parse `books.chapters`; move-out must cover every old audio file), then rerun the assembly — no re-render needed.
- **02:10 — duplicate concurrent pass (race), no new state:** the 01:20 pass ran 44 min (gates → 17-min build → terminal branch), spanning the 01:40 cron fire, so a second instance executed the same terminal branch concurrently: `pull_and_gate --once` was a no-op (10/10 PASS unchanged), the M4B was rebuilt byte-identically (1,017,790,689 B — started only after the first build finished, so no concurrent ffmpeg writes), the same line-147 `TypeError` reproduced, and **zero writes** were re-verified (old m4b + Dave's progress row untouched on docker-vm). The failure alert was **intentionally not duplicated** — one terminal outcome, one alert — and the schedule disable was re-verified (`enabled: false`). Ops note if this schedule is ever re-armed: a pass that runs past the next cron fire spawns a concurrent instance; guard the ~20-min assembly (lockfile) or lengthen the cron interval.
- **03:11 — DELIVERED by the 02:00-spawned third instance (the concurrency note above proven again):** the assembly was fixed in-session, every ABS write still going through the script: (1) `audioFiles` elements parsed as objects (the line-147 double-decode); (2) the swap now moves **all** old audio out — 11 old mp3s + stale build junk to `AS_old_tracks_SUPERSEDED_2026-09-26/`, old m4b to `Armed Struggle_SUPERSEDED_2026-09-26.m4b`, nothing deleted; (3) `database is locked` on the progress UPDATE fixed with `.timeout 10000` + retries (the running ABS container holds brief write locks); (4) **watcher race:** ABS's file watcher rescanned the swapped item before the remap ran, so the old chapter map was read from the item's pre-scan `metadata.json` (sanity-checked against the new total) and the remap is once-only via a `.as_remap_done` marker. Verified read-only: item `7039379c` = single new m4b (ino+size match, **10 new chapters**, 16.37 h), progress remapped **11130.18 s → 9258.36 s = 39.92 % into new ch2** (old timeline 39.92 % into "Two New States" maps to the same fraction of new ch2). **Success alert sent 03:11 (`ok:true`); schedule re-confirmed disabled.** Open for Dave's ear: chapter listening verdicts, and whether the preserved `18 - Afterword.mp3` (superseded, kept) should get a 10-section-pipeline counterpart.
- **~09:30 — CLOSE-OUT (Dave: "this book is done"). Post-delivery position wrinkle, measured and fixed:** Dave's player had stayed open from before the swap; his 06:55 listen (he reports ~30 s) resumed from the client's **cached old-book absolute position (~3:06)** and pushed 11,190.66 s over the remap. Re-wrote **9,258.36 s** via sqlite (before/after verified), he closed the player fully, reopen fetched the server value. **Swap rule (settled, applies to every future ABS swap): after remapping a position in the DB, the listener must fully close the player and reopen fresh — a stale player pushes its cached absolute position back over the remap.**
- **Burn stopped:** both Colab L4 sessions (`render`, `render2`) and the khpi5 watchdog were stopped after delivery (`colab stop` ×2, "No active sessions found"); the `as-delivery-watch` schedule stays in place, **disabled**, as its own record. **Final spend: $0 cash; ≈118 of ~197 Colab compute units (≈77 attached L4-hours across both lanes, incl. the ~23-unit 2026-09-25 waste already recorded above).** Wall clock: lanes up 2026-09-24 18:27 → M4B built 2026-09-26 02:54 → live in ABS + alerts 03:11. Full delivery: 10/10 gates PASS (word 0.9846–0.9944, coverage 93.2–96.5 %, 982 min / 16.37 h), 7,173 sentences, zero render failures in the final pass.

### 24–25 September 2026 — Prep-bug audit + headless Colab pipeline stood up — **L4 rendering in flight; harvest loop mandatory**
- Dave's "18xx read as 1,800" report exposed a prep-bug class: year expansion covered only 1900–2099. Audit found more (decades "1920s", times "8.45 p.m.", ".45" calibers, "£10,000" butchery, compound ordinals "twenty-onest"). All fixed in canonical **`scripts/as_prep.py`** with hard unit tests; payloads regenerated — **zero stray digits book-wide** (MI6/M60 acronyms excepted by design). Consequence: the 23 Sep Kaggle Preface/Ch1 renders are **superseded** (predate the fixes).
- **Pipeline:** official `google-colab-cli` on khpi5 (Linux-only — the Pi is the control plane; Windows unsupported). L4 provisioned (~197 compute units, **1.54 units/h measured** → 100+ GPU-h; book needs ~40–55). Gotchas fixed and recorded: CLI 0.7.2 needs `jupyter-kernel-client` 1.0.2 + `KernelClient→JupyterKernelClient` shim in `colab_cli/runtime.py`; **Python 3.10 venv mandatory** (fish-speech pins `datasets==2.18.0`, no 3.12/3.13 wheels; uv backtracks to a Rust tokenizers build) — runner self-bootstraps and re-execs.
- **Auth:** OAuth device flow approved once on the AI Pro account (authuser=2); token persists on khpi5. Colab-mcp browser-bridge installed/approved but **superseded by the CLI** (no tab babysitting, account pinned).
- **Resilience lesson:** first L4 session reclaimed 40 min into the Preface — nothing had left the VM → total loss. The **harvest loop** (`/tmp/harvest.sh` on khpi5, 4-min cycle → `/tmp/harvest/`) is now load-bearing: a chapter counts only once downloaded and gated. Runner state `/content/as_state.json` makes re-provision restart-within-chapter cheap.
- **Lanes status:** Kaggle weekly 30 h cap hit 23 Sep (fallback kernels staged; auto-retry loop left running); **Lightning free tier could not start GPUs without a linked payment method** (400 PermissionDenied verified 24 Sep; T4_X_2 also silently fell back to CPU) — excluded then, **but reversed 24 Sep ~20:00: Dave linked a payment method + added balance, GPU start verified working (real Tesla T4 via `switch_machine(T4)`, then stopped)**. Modal remains vetoed (zero credits). Lightning key retained: `.secrets/lightning_api_key` (used with `LIGHTNING_USERNAME=david-mep9n`).
- Ops note: local Windows shell tooling was removed mid-session; repo/doc/git work now runs through the federated win-desktop-commander / khpi5 desktop-commander over mcpproxy. Deepgram/Flux verdicts from the same day recorded in DECISIONS (Rufus/Colin = general-novel candidates).
- **Preface gate PASSED 2026-09-24 17:2x:** harvested 17:06 → landed in `evaluations/new-engines/output/` + served; waveform 12.3 min, RMS 0.0969, 0 saturated/quiet; ASR SRC 1920 vs 1876 words (0.977), content coverage 95.5%, first/last lines verbatim. Chapter 1 rendering (ETA ~3.2 h); note the runner self-caps at 10 h — if it exits with "10h budget", re-run `colab exec -s render -f /tmp/launch.py` on the same VM to continue from state.
- **Gate automation (2026-09-24 22:35):** `scripts/gate_book_chapter.py` is now THE delivery gate for book chapters — streaming waveform health (RMS band 0.02–0.30, mean|diff| > 0.002, no ≥2 s full-scale plateau, no dead 30 s window) + faster-whisper `base` ASR against the exact prepped payload (`scratch/as_book/<slug>.json`), thresholds word-ratio ≥0.93 and coverage ≥0.90, report persisted to `<name>.gate.json`. **Validated by reproducing the preface's recorded waveform exactly** (12.3 min, RMS 0.0969); its ASR re-check: SRC 1,912 vs 1,900 (**0.994**), coverage 96.5%, boundary 1.0/1.0 — PASS. (Re-check numbers run slightly above the original 0.977/95.5% record; both clear thresholds.)
- **ch1 gate PASSED 2026-09-24 22:4x** (ONE — The Irish Revolution 1916–23): 742/742 sents — banked count **exactly matches** the source payload (no truncation/misplacement), 103.6 min, waveform RMS 0.0988, mean|diff| 0.00653, 0 plateau, 0 quiet windows; ASR SRC 16,254 vs 16,163 words (**0.994**), coverage **94.7%**, WER 0.061, boundary first 0.933 / last 1.0. Superseded 23 Sep ch1 (641-sent pre-fix payload) renamed `…_SUPERSEDED_20260923` so it cannot enter the M4B.
- **Harvest-loop wedge (incident → fixed 22:26):** `harvest.sh`'s un-timeboxed `colab exec` probe hung **2 h 19 m** on `render2` from ~20:05, freezing the loop — ch1 (rendered 21:47) was never pulled. Killed the wedge, added `timeout 90` on probes + `timeout 300` on downloads, restarted; proof-pull of ch1 succeeded immediately (149,206,509 B). A local arm now auto-pulls + auto-gates every remaining chapter (5 min cycle, atomic `.part` → rename). ch4 already rendered and entered the pipeline at 22:35. Total spend to date: **$0**.
- **ch4 gate PASSED 2026-09-25:** 687/687 sents, 89.6 min, waveform RMS 0.0977, ASR 0.993 word ratio / 95.1% coverage.
- **ch2 gate PASSED 2026-09-25 (New States 1923–63 — Dave's chapter):** 652/652 sents, 96.2 min, waveform RMS 0.0975, ASR 0.990 word ratio / 93.4% coverage. Harvested 02:14, gated by `scripts/pull_and_gate_book.py`.
- **ch5 gate PASSED 2026-09-25:** 742/742 sents, 103.0 min, waveform RMS 0.0979, ASR 0.991 word ratio / 94.8% coverage. Harvested 03:16.
- **Delivery-arm restart (2026-09-25 ~06:39):** the original ad-hoc pull+gate loop died silently with an agent session restart, leaving ch2/ch5 ungated in the harvest for ~4 h. Replaced by the committed `scripts/pull_and_gate_book.py` (atomic `.part`→rename pulls with remote size check, idempotent — gated sections are never re-pulled or re-gated — ALLDONE summary, rc 0 all-PASS / 2 any-FAIL).
- **Lane crash incident (2026-09-25 ~13:30, fixed):** both lanes crashed after their clean prefixes with `FileNotFoundError: payloads/ch4\n.json` / `conclusion\n.json`. Root cause was double: the launch had **mistyped render's scope** (`ch1,ch2,ch3,ch4` — ch8 was never in any lane's scope; the crash is the only reason ch4 wasn't rendered twice) and the running parser had **no strip**, so each file's final entry carried a `\n`. No work was lost — `as_state.json` held every banked chapter and per-sentence WAVs are banked per slug. Both lanes were re-scoped (`render`→`ch8`, `render2`→`conclusion`) and relaunched **on the warm VMs** (weights still resident — no cold start) at 13:45. The repo parser was fixed to strip-then-filter (the intermediate filter-only form silently dropped the polluted entry = a book missing a chapter, no error) with a pinning test.
- **Why it sat broken for hours — the watchdog crash-looped instead of escalating.** The khpi5 watchdog was alive the whole time and dutifully relaunched the dying runners **every 15 minutes from 11:46 to 13:38 (7 relaunches per lane)**, each dying within seconds on the same poisoned scope. A log full of `RELAUNCHED` lines looked like health; nothing alarmed. Fix (2026-09-25 15:04): the watchdog now caps relaunches at **3/hour per lane**, then writes `/tmp/harvest/ALARM_<lane>_crashloop.txt` and STOPS — the delivery arm prints any ALARM file at the top of every 5-minute cycle, and the alarm self-clears on the first healthy probe. Watchdog restarted and verified (fresh pid, one clean cycle, both lanes probed ALIVE with 1 chapter remaining each).
- **Running total gated: preface ✅ ch1 ✅ ch2 ✅ ch3 ✅ ch4 ✅ ch5 ✅ ch6 ✅ ch7 ✅ (8/10, all PASS)**; ch8 + conclusion rendering since 13:45, ETA ≈ 16:00–16:20.
- **Gate-source verification (measured 2026-09-25, not assumed):** the production bundle was downloaded from khpi5 (`/tmp/as_bundle.zip`) and diffed against `scratch/as_book/*.json` — **all 10 payloads byte-identical**, so every gate has compared ASR against exactly the text the lane rendered. The bundle has **no `manifest.json`** (and carries an extra `cillian_irish_dry.wav`), so `fish_colab_runner.py` falls back to its hardcoded `BOOK_TAG=armed_struggle` + `ORDER=[preface,ch1..ch8,conclusion]` — that is why production slugs are unpadded (`ch1`, not `ch01`).
- **Discrepancy found — `scripts/fish_bundle.py` cannot reproduce this book's bundle.** It derives slugs as `f"ch{idx:02d}"` from `chapters.list_renderable_chapters()`, which returns **24** sections for `fixtures/armed_struggle.epub`, versus the 10 sections `scripts/regenerate_as_book.py` maps by `index_split_*.html`. A bundle built by the repo script would therefore carry `ch01..ch24` slugs, a manifest that overrides the runner's ORDER, and payloads that no gate source exists for. **Do not queue *The Armed Struggle* through the webapp lane path until the chapter mapping is reconciled**; the in-flight render is unaffected (bundle already built, running on the hardcoded path). Affects future webapp-driven renders only.

### 23 September 2026 — BOOK PRODUCTION underway — **Preface ✅ + Chapter ONE ✅ (both gated); Chapter TWO rendering** — *SUPERSEDED 2026-09-25: renders predate the year/decade/time/ordinal prep fixes; Colab re-render in flight (see entry above)*
- **Preface**: 78/78 sentences, RTF 2.82, 0 failures, 12.2 min, ASR-complete. Re-rendered once after prep fix.
- **Chapter ONE (Irish Revolution 1916–23)**: **641/641 sentences, RTF 2.78, 0 failures, no re-rolls needed, 102.2 min**, waveform gate clean, ASR content coverage **94.7%** after year-digit normalization (remainder = ASR mishearing proper nouns + digit-form normalization; no systematic drops). First/last passages match source.
- **Chapter TWO (New States 1923–63 — Dave's chapter) rendering now.** Remaining: ch3 (1,152 sents — largest, ~8h), ch4–8, conclusion. All banked/resumable.
- Recipe held at production scale with zero manual intervention. Total spend: $0.
- **Incident note:** Windows temp cleanup wiped `%TEMP%\opencode` (served audition files + analysis venv). Book renders were safe in `evaluations/new-engines/output/` (durable-copies discipline paid off); lab clips remain re-downloadable from their Kaggle kernels; venv rebuilt. Serve dir recreated with book files.
- After all 10 sections: build chaptered M4B, replace audio in ABS item `7039379c`, rescan, remap Dave's position (39.9% fraction into "New States 1923–63").

### 23 September 2026 — BOOK PRODUCTION launched — Preface rendered; Chapter ONE next
- Dave approved the locked recipe ("perfect... this is the answer for this book") and ordered the **whole book from the Preface**, replacing his existing ABS copy while preserving his exact progress. Tánaiste respelling corrected ("Tawnashta") per his stress-test catch.
- Method codified in **`CILLIAN-RECIPE.md`**; book-wide payloads in `scratch/as_book/*.json` (10 sections, 152,359 words, zero digit-years); production renderer `scripts/prepare_kaggle_fish_as_book_chapter.py <slug>`.
- Year-less ordinal dates fixed in prep ("9 October" → "the ninth of October") after the first Preface render surfaced it.
- Plan: sequential chapter kernels (~53 GPU-h total ≈ ~2 weeks free quota); ABS swap + progress remap at the end.

### 22 September 2026 — LOCKED-RECIPE stress test — **PASS: dual-ref routing, dates/ordinals/numbers/currency all spoken correctly; 0 failures**
- Made-up 2-paragraph stress text (ordinals "12 July 1921", year ranges, "4,500", "55,000", "£15 million", em-dashes, curly apostrophes, dramatic quote mid-flow, deliberately-unrespelled killer Gaelic names: Caoimhghín Ó Caoláin, Glounthaune, Cnoc na Gaoithe).
- Kernel `fish-stress-lab` v3: **RTF 2.78x, 0/8 failures** (auto re-roll armed but unneeded), final waveform gate pass. ASR completeness: **every sentence present in order**; "the twelfth of July nineteen twenty-one" ✓, "nineteen twenty-three" ✓, "four thousand five hundred" ✓, "fifteen million pounds" ✓, "the tenth of August nineteen twenty-seven" ✓; quote delivered complete via expressive-tail ref.
- Known limits (by design): unrespelled raw Gaelic names mangle (lexicon is the fix — that's its job); "Dawl Air-inn" heard as "Dol Ehrin" once (ASR weakness or mild drift — Dave's ear decides on the chapter).
- **Recipe now locked for chapter production**: narration = full 28s ref @ t0.85; quotes = expressive-tail crop @ t0.85; curly apostrophes; years/ordinals/numbers/currency→words; orphan merge; per-sentence banking + health gate + auto re-roll (seed 43/44); silence-trim + 0.18s/0.50s natural gaps; mastering chain; ASR completeness check before delivery.
- Next: Dave hears the stress clip; on approval, chapter re-render of "New States 1923–63" with the full recipe, then paced book production.

### 22 September 2026 — Drama round 2 verdict + expressive-reference lab — **crops of the 28s clip as emotion anchors; verdict pending**
- Round-2 pace verdicts: atempo 0.85 "still too fast", 0.88 "not quite right" (note: arm-level generation variance confounded the comparison — raw lengths differed before tempo), period surgery "nice but still flat or run on". Root complaint: **the quote is emotive and none of the takes convey it** — Fish anchors emotion on the reference, and both refs are flat interview cuts. Fish has no emotion control parameter.
- Fix hypothesis: **emotionally-charged reference crops**. Silence-mapped the 28s Cillian clip; cut three expressive crops (`crop_emotional_list` 8.4s, `crop_power_of_art` 3.8s emphatic ending, `crop_expressive_tail` 9.9s) into the private refs dataset (v2) with transcripts.
- Lab `fish-emoref-lab` rendered 4 arms (D quote, temp 0.85, refs: emotional-list / power-of-art / power-of-art@t1.0 / expressive-tail) — all ok, served. **Verdict pending.** If one conveys emotion without breaking the accent, production rule = narration uses the full-ref recipe; dramatic quotes use the chosen expressive crop.
- Fallback if all still flat: Deepgram Rufus/Colin for quote-heavy passages (paid, ~$3/book for quote fraction) — Dave's call; or accept restrained delivery.

### 22 September 2026 — Verdicts: Rufus/Colin "very good" (general-novel list); drama arms all too fast → pace arms v2 served
- Deepgram Flux **Rufus and Colin (expressivity=1): "both very good"** — recorded as top general-novel candidates (preset voices; cannot be Cillian; paid per character).
- Drama line, full ref, round 1 (t0.7 / t1.0 / atempo 0.93 / no-comma): **all too fast** — the 28s ref's interview pace transfers, and 7% slowdown was insufficient. Round 2 served: **atempo 0.85**, **atempo 0.88**, **comma→period surgery** (short declarative sentences force the model to breathe), and **periods + atempo 0.9**. Verdict pending.
- Recipe state: narration LOCKED (Cillian, full 28s ref, temp 0.85, curly apostrophes, silence-trim + natural gaps). Open: dramatic-line pace, plus queued prep fixes (ordinal dates, orphan merge, per-sentence re-roll).

### 22 September 2026 — Lab verdicts round 2 + Deepgram assessed for Cillian — **curly kept; ordinal-date + dropped-word bugs logged; Deepgram = no cloning, presets only**
- Apostrophe lab verdicts: S1 all four arms identical, **the chapter's weird pause did NOT reproduce** (stochastic per-sentence render variance, not the apostrophe — curly stays, book default). S2 curly fine; straight mispronounced Dáil Éireann in one arm (stochastic again); comma-smoothing "a little bit off".
- v2.1 chapter verdicts: solid voice, **lacking emotion, quotes flat** (drama lab arms served separately); two completeness defects logged for the prep/queue: **ordinal dates read cardinally** ("Sunday 10 July" must become "the tenth of July") and **a dropped word** ("a" before "volunteer went"). Per-sentence re-roll for stochastic defects (dropped words, stray pauses) is now a production-queue requirement since banking makes it cheap.
- Drama-lab arms (D × full ref: t0.7 / t1.0 / atempo 0.93 / no-comma) rendered and served — verdict pending.
- **Deepgram assessed for the Cillian voice: not possible.** Official developer docs checked 2026-09-22 (full index + TTS/Flux/voices pages): no voice-cloning or custom-voice product exists on the platform; all voices are presets. Irish coverage: Aura-1 `angus` (already rejected by ear 2026-07), Flux `maeve` (female only). What Deepgram DOES add: Flux TTS `/v2/speak` with `expressivity` (-2..2, beta, calm↔animated) and `speed` (0.5–1.5), Aura-2 per-word pronunciation overrides. Book cost at documented Aura-2 pricing ($0.030/1k chars): ~900k chars ≈ **$27 — violates the zero-cost rule**; sample clips of draco/arcas (Aura-2) and rufus/colin (Flux, expressivity=1) rendered for reference (~$0.03 actual).
- **General-novel applicability (Dave's standing note):** findings failing the Irish bar stay on record for books where accent/lexicon don't matter — Deepgram Flux (expressivity+speed, paid), Supertonic-3 (free CPU presets), Higgs 3 (needs H100-class), Gemini Achernar (free quota-paced) remain candidate narrators for generic novels.

### 22 September 2026 — Emotion lab — **10 arms rendered (temp x reference); Dave's picks pending**
- Dave asked for emotion in the narration. Lab matrix: dramatic sentence (killer's quote, D) + neutral narrative (N) x temperature {0.7, 0.85, 1.0} on the dry ref; then 0.85 with the unused **28s full Cillian clip** (transcript captured via offline Whisper) and with **both refs as multi-reference** (`generate_long` accepts prompt lists).
- All 10 arms rendered + gated + served (`lab_{D,N}_t{07,085,10}_dry`, `lab_{D,N}_t085_full`, `lab_{D,N}_t085_both`).
- Infra note: kernel source size limit (~1 MB) forces reference audio through a **private Kaggle dataset** (`davedavedavedavenm/cillian-refs` + refs.json transcripts, mounted at /kaggle/input) — the established pattern for future kernels.
- Pending Dave's picks: temperature sweet spot, ref choice, then production recipe = winning punctuation style + winning temp/ref + orphan-merge + trim/natural-gap assembly. Chapter re-render only after that.

### 22 September 2026 — Dave v2 verdict + sentence-lab turn — **accent still somewhat American; pauses robotic ("by his death......Kevin...O'Higgins"); NO whole-chapter renders until recipe locked**
- Dave's verdicts: v2 accent "just a bit too American still"; weird pauses, "doesn't sound like natural flowing speech"; specific defect at the Kevin O'Higgins sentence. Also directed: iterate at sentence level, not per-chapter.
- Prime suspect identified: **all apostrophes in the source are curly Unicode (O’Higgins ×10, IRA’s, didn’t…)** — never tested (tough-Irish audition had no apostrophes); plus long comma-rich sentences inviting mechanical pauses.
- Sentence lab `fish-ohiggins-lab` (8 arms, all rendered ok): S1/S2/S3 × curly vs straight vs spaced apostrophe vs comma-stripped, temp 0.7, per-arm mastered mp3s served for Dave's per-sentence picks.
- Pacing-only fix built from existing v2 banked audio (no re-render): **v2.1** — per-sentence silence-trim + natural gaps (0.18s sentence / 0.50s paragraph) replacing mechanical 0.35/0.65s; 92.2 min, gate pass, served.
- Accent lever queued behind lab results: **multi-reference anchoring** (cillian_irish.wav = 28s longer cut of the same Cillian source, transcript captured; generate_long accepts prompt_text/prompt_tokens lists) alongside the winning punctuation variant.

### 22 September 2026 — AS ch2 v1 verdict + v2 fixes — **voice drift/pacing/years flagged by Dave; v2 rendered + spliced; A/B awaiting ear verdict**
- Dave's verdict on v1: voice sometimes goes American; pacing sometimes poor/running on; year ranges ("1911-1921") read digit-wise instead of "nineteen eleven to nineteen twenty-one".
- v2 fixes (kernel `fish-as-newstates-cillian-v2`, ~4h15m, $0): (1) full year expansion — ASR confirms spoken-word years ("March nineteen thirty-four General Army Convention" transcribed as "March 1934"); zero digit-years in payload; (2) paragraph-aware assembly gaps (0.65s paragraphs / 0.35s sentences) + abbreviation-safe splitting (615 sentences vs 504); (3) **temperature 1.0 → 0.7** to anchor accent/prosody — the change that needs Dave's A/B ear.
- One orphan fragment failed in v2 ("At the", a broken-paragraph split inside "At the army's March 1934…"): rendered via candidate kernel ("At the" / "At the," — both passed) and spliced; first splice silently skipped the failed index (checked `ok` before the fix branch) — re-spliced and ASR-verified: "…working-class basis at the Army's March 1934 General Army Convention…".
- **Structural fix queued for the production builder: merge orphan fragments (<4 words, no terminal punctuation) into the following sentence during text prep** — this class (v1: "F.", v2: "At the") then cannot occur.
- Final v2: 94.8 min, RTF 2.6, waveform gate pass. A/B links: v1 `armed_struggle_ch2_newstates_cillian.mp3`, v2 `armed_struggle_ch2_newstates_cillian_v2.mp3`.

### 22 September 2026 — Armed Struggle ch2 "New States 1923-63" overnight render — **COMPLETE + spliced fix; awaiting Dave's listening verdict**
- The actual chapter Dave is listening to (39.9% in; 95.6 min professional audio). 14,583 words from his own calibre EPUB, repo lexicon + chapter glossary (Fianna Fáil→"Fee-na Fawl", standalone Dáil/Éireann, Sean→"Shawn", Eamon→"Aymun", **IRA→"I-R-A"** letter-reading). Kernel `fish-as-newstates-cillian`, ~4h10m wall on free Kaggle T4×2, $0.
- **RTF 2.56x** (503/504 sentences passed; one bare initial "F." of *F. L. Green* produced no audio — fixed by a candidate-letter kernel ("Ef."/"Eff."/"F."/"F" — all rendered; "Ef." spliced in) and local re-master. ASR spot-check at the splice confirms "F-L. Green's 1945 novel, Odd Man Out" with correct flow.
- Waveform gate on final: 93.3 min, RMS 0.096, zero saturation. Files landed in `evaluations/new-engines/output/` and served locally.
- Measured basis for full-book production: **~42 GPU-h for 16 audio-hours (RTF ~2.6)** ≈ 1.5 weeks of free quota paced per chapter; a 95-min chapter ≈ 4.2 h.

### 21 September 2026 — Fish S2 Pro full-chapter PILOT (optimized harness) — **COMPLETE; measured RTF 2.62x; 0/200 sentence failures; Dave's listening verdict pending**
- Chapter: Sophie's World Ch 6 "Fate" (the chapter Dave is listening to; 15.5 min rendered vs 16.4 min professional narration; 2,851 source words). Kernel `fish-sophies-fate-cillian` v2, free Kaggle T4×2, $0.
- **Measured RTF 2.62x** — 5.7x faster than the audition harness (15.03x): the single-process driver (AR + caches + codec loaded once, codec split to cuda:1) removed the per-sentence reload that dominated the audition number.
- Gates: all 200 sentences passed in-kernel waveform checks; independent local re-check of the master (RMS 0.093, zero saturation, 928.9s); faster-whisper ASR = 2,853 words vs 2,851 source — word-complete, correct order.
- **Whole-book math (measured basis):** 16-h book ≈ 42 GPU-h at RTF 2.62 single-AR-GPU (~1.5 weeks of ~30 h/wk free quota); 2-GPU sentence sharding (not yet built) would roughly halve wall time. A 95-min Armed Struggle chapter ≈ 4.2 GPU-h.
- Pilot builder: `scripts/prepare_kaggle_fish_sophies_fate.py`. Gotchas baked in: install runtime BEFORE importing torch (torchaudio ABI), codec-patch touches 4 call sites, `PYTHONUTF8=1` for kernel push with unicode text.
- **Dave's ear verdict pending — if it passes, the Armed Struggle production path is settled (Fish S2 Pro + Cillian + lexicon, chapters paced across free Kaggle quota).**

### 20 September 2026 — Fish S2 Pro bounded retry (flat Cillian ref) — **rendered on free Kaggle T4×2; VOICE PASSES by ear; pronunciation is the open issue**
- **Dave's listening verdict (2026-09-20): "Fish S2 Pro retry voice is perfect"** — the flat-Cillian hypothesis is confirmed: the 2026-09-18 rejection was theatrical prompt prosody transfer, not the engine. The voice/timbre gate is now passed on the toughest test we have.
- **Open issue: pronunciation of hard Irish terms** (Dáil Éireann, Taoiseach, Tánaiste, etc. as-spelled). ASR heard "Padreik Paris", "deal era", "Toshak" — consistent with the engine reading anglo spelling literally.
- Plan of attack (in flight): deterministic proper-noun respelling lexicon applied at preprocessing (only exact watch-list tokens, engine-agnostic), A/B auditioned on the same kernel/text. Note: the repo's old respelling ban originated from a misdiagnosed formatting artefact (AGENTS rule 7 context) — this bounded audition re-tests that boundary with Dave's ear as judge. Fine-tuning is not viable (9.5s of reference audio); a longer reference does not teach out-of-distribution words.
- **Respelled A/B take rendered 2026-09-21** (`fixtures/irish_pronunciation_lexicon.json`, kernel `fish-s2pro-tough-irish-respelled`, same voice/seed/chain, health-gated: 52.3s, RMS 0.094, no saturation, ASR-complete). ASR shows the intended shift on most terms ("Dawl Air-inn"→"doll air in", "Doon Leery"→"Dune Leery", "Portleesh"→"Port Leish", "Teeshock"→"T-Shock", "Shin Fayn"→"Sinn Fein"); uncertain: "Pawdrig Peerse"→"Podrick Pierson", "Cahal Brooah", "Preev Aira". **Dave's ear verdict on the lexicon pending — per-term tuning is data, not code.**
- The 2026-09-18 rejection named its own remedy (flat, non-theatrical studio prompt). Retry used `cillian_irish_dry.wav` + transcript on the tough-Irish paragraph, seed 42, per the rejection-boundary rule.
- Result: **all 6 sentences passed waveform health gates** (kernel-side AND independent local re-check: 54.1s, RMS 0.095, zero saturation) and a faster-whisper-base ASR completeness pass (full passage, correct order, no truncation). Kernel `fish-s2pro-tough-irish-cillian` v9, RTF **15.03x** on free T4 — viable for auditions, slow for books.
- Runtime notes that made T4 possible: S2 Pro stack needs >16 GB so the **DAC codec was split onto the second T4** (patched `inference.py`: `CODEC_DEVICE` env, 4 call sites); `--half` (current main replaced `--precision`); apt `portaudio19-dev` before `pip install -e`; weights via `snapshot_download`. Builder: `scripts/prepare_kaggle_fish_s2pro.py`.

### 20 September 2026 — Chatterbox CPU Cillian voices (Nano dry/full, Turbo) — **tested on Tough Irish Words; rejected by ear**
- Dave's verdict on all three arms: *"all those nano ones are shit"*.
- Arms: `chatterbox-nano_dry`, `chatterbox-nano_full` (Zorin :8006, RTF 0.77–0.80), `chatterbox-turbo_full` (:8004, RTF 1.95), human `cillian_irish_dry` reference, seeded, mastered chain.
- Consequence: the Chatterbox-family CPU route to Cillian+Irish is **closed**, consistent with the earlier regional-accent-closure decision; local CPU default narrator remains Beatrice/Nano for UK content only. The CPU-Cillian ladder now runs: Higgs TTS 3 (Kaggle, Cillian clone, RTF 1.67, awaiting Dave's listening verdict) → Breeze 2 (current production winner).
- First-party: rendered via the deployed Zorin services; no engine/voice changes made.

### 20 September 2026 — Live landscape sweep vs the July review: 4 new open-weight candidates + 3 reconsideration triggers — **test/watch; listening in progress Sept 2026**
Sources: vendor model cards, checked 2026-09-20. **All benchmark numbers below are vendor-reported and unverified by our listening gate.**

- **Higgs TTS 3 (`bosonai/higgs-tts-3-4b`, ~4B, released early Sep 2026) — TEST, top priority.** *→ CLOSED 2026-09-20: booted on free T4 but output numerically invalid; H100-class hardware required (see Tested note).*
  - Vendor SeedTTS WER 1.11 (vs Fish S2-Pro 1.31, OmniVoice 1.21, Qwen3-TTS-1.7B 1.30); top emergent-TTS win-rate vs Fish/Qwen/IndexTTS-2/MOSS/OmniVoice. Zero-shot cloning, 100+ languages (Irish in the WER 5–10 "usable" tier, US/UK/AU English in the polished tier), inline `<|emotion|>/<|prosody:pause|>/<|prosody:speed|>` control tokens, 24 kHz.
  - This release **satisfies the recorded Higgs V2 boundary in `DECISIONS.md`** ("reopen only for a materially improved official release").
  - Licence: Boson Higgs TTS 3 Research & Non-Commercial + Creator Use Grant explicitly covering audiobooks with attribution; personal listening use is inside the non-commercial grant (same class as BreezeBlue already in production).
  - Serving: SGLang-Omni or vLLM-Omni OpenAI-compatible `/v1/audio/speech`; weights gated on HF (licence acceptance + token required). Card hardware claim is H100; T4/L4 fit unverified — first-run risk is runtime, not licence.
  - First-party links: [model card](https://huggingface.co/bosonai/higgs-tts-3-4b), [blog](https://www.boson.ai/blog/higgs-audio-v3-tts), [SGLang cookbook](https://sgl-project.github.io/sglang-omni/cookbook/higgs_tts.html).
  - **Tested on free Kaggle T4 2026-09-20** (`scripts/prepare_kaggle_higgs3.py`, kernel `davedavedavedavenm/higgs3-tough-irish-cillian` v7): tough-Irish paragraph, Cillian dry-ref zero-shot clone, seed 42, nominal RTF 1.67 free — **OUTPUT INVALID: waveform is saturated DC plateau (RMS 0.98, mean sample delta ~0); Dave heard clicking only.** The engine "ran" on T4 but numerically collapsed; vendor hardware-support section lists **1×H100 only**. Higgs TTS 3 is **not runnable on free hardware** (T4 fp16 collapses; fp32 exceeds 16 GB; no free Ampere+ exists). Reopen only when free Ampere/Hopper compute or vendor adds validated consumer/Turing support.
  - Runtime findings preserved for any future attempt: runnable on T4 needed vllm 0.29 + vLLM-Omni **git main** (registry missing from all pypi releases), deploy-yaml `attention_backend FLASHINFER→TRITON_ATTN` (T4 sm_75) and stage0 `max_model_len 8192→4096` (KV fit) — it boots and "synthesises" but see validity note above. Serving schema is `ref_audio` base64 data-URL + `ref_text` (vendor vLLM client), not the `references[]` shape in the model card (that is SGLang's).
  - **Process lesson applied by this failure: every audition file must pass a waveform health gate before delivery** (RMS in speech band ~0.02–0.3, mean|diff| > 0.002, no >2s full-scale plateau), duration AND a spot ASR/completeness check. Length/size alone proved nothing again — repo Rule 1, re-paid.
- **Mistral Voxtral-4B-TTS-2603 (Mar 2026) — TEST.**
  - Frontier open weights, 20 curated studio preset voices (no cloning needed — avoids the prompt-prosody contamination mode recorded for Fish S2 Pro), 9 languages incl. EN/NL/FR/DE with dialect claims, streaming, RTF 0.103 (vendor, H200, concurrency 1), ≥16 GB VRAM.
  - Licence CC BY-NC 4.0 — personal non-commercial listening use permitted; commercial use is not.
  - First-party links: [model card](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603), [blog](https://mistral.ai/news/voxtral-tts), [paper](https://arxiv.org/abs/2603.25551).
- **Supertone Supertonic-3 (May 2026, 99M ONNX) — TEST, cheapest first.**
  - Runs fast on **CPU** (vendor: beats larger baselines measured on A100; card shows an audiobook sample), 31 languages, `<laugh>/<breath>/<sigh>` tags, OpenRAIL-M.
  - Boundary: open-weight voices are fixed presets; zero-shot custom-voice styles route through a **paid** Voice Builder. If a preset clears the floor by ear it displaces Nano/Beatrice as free-local default for the whole back-catalogue with zero cloud quota; if not, closed.
  - First-party links: [model card](https://huggingface.co/Supertone/supertonic-3), [GitHub](https://github.com/supertone-inc/supertonic), [audio demo](https://supertonic3.github.io/).
- **Maya Research maya1 (3B, Apache-2.0, Nov 2025) — SKIP for now.** Voice-design + 20 emotion tags, English-only, 16 GB VRAM; card carries no reproducible benchmarks and heavy self-claims. Lower priority than the three above. [Card](https://huggingface.co/maya-research/maya1).

- **Reconsideration triggers recorded (no verdicts changed here):**
  1. **Fish S2 Pro bounded retry** — the Sep-2026 rejection names its own remedy ("perfectly flat, clean, non-theatrical studio prompt"); `chatterbox/voices/cillian_irish_dry.wav` is now that prompt. Under the rejection-boundary rule this is a materially different controlled hypothesis.
  2. **CosyVoice 3 path inconsistency** — `DECISIONS.md` keeps the official Kaggle runtime as "keep / integration candidate" ("30-minute render listenable") while the Sep-19 **Modal wrapper** (wetext/vllm build) rendered "garbled". A wrapper failure is not an engine verdict; one official-runtime Kaggle arm would close the thread.
  3. **Zero-cost economics** — Modal's $30/month free credit exceeds the ~$24 measured full-book Breeze cost, and the render already banks completed chapters, so pacing across the monthly reset is a true $0 path; separately the recorded Breeze T4 Kaggle figure (RTF 7.86) is explicitly "without FlashAttention" and has never been re-measured with it.

### 05 September 2026 — Audio8 TTS Preview 0.6B ONNX INT4 — **tested; rejected for audiobooks**
- **What was tested:** Full non-fiction chapter passage from *Breakneck: China’s Quest to Engineer the Future* Chapter 1 ("Engineers vs. Lawyers", first 2 pages, 456 words normalized across 18 complete sentences). Synthesized on Zorin i5-12400 CPU (4 threads, RTF 3.032, peak RSS 3.94 GiB).
- **Listening Verdict:** Dave rejected: *"garbled, loud then soft... not great"*.
- **Diagnosis:** Audio8's architecture is explicitly optimized for short prompts (<150 characters). On continuous multi-sentence passages with longer clauses, INT4 codebook drift and local gain scaling fail severely, causing volume pumping and garbled phonemes.
- **Decision:** Formally rejected and closed for continuous audiobook narration. See `DECISIONS.md`.
- First-party links: [runtime](https://github.com/Audio8-AI/Audio8_TTS), [ONNX INT4](https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4).

### 05 September 2026 — Breeze TTS 2 (3.5B) — **tested; Voice Direction impressive, Voice Design drift, compute-heavy**
- **What was tested:** Evaluated on Kaggle Tesla T4 GPU (`davedavedavedavenm/breeze2-breakneck-audition`) across two arms on *Breakneck* Chapter 1 (456 words):
  1. *Voice Design* (pure text prompt "British male narrator", zero audio reference): 17 chunks, 184.48s audio, RTF 7.781 on T4 (wall time 23.9m), 7.91 GB VRAM. Dave's listening verdict: *"voice seems to change each sentence? weird!"*. Cause: prompt-based voice design resamples speaker latents per chunk. Proper pattern requires generating a 15s reference WAV once, then using Voice Direction.
  2. *Voice Direction* (Arthur clone): 17 chunks, 191.84s audio, RTF 7.861 on T4 (wall time 25.1m), 7.97 GB VRAM. Dave's listening verdict: **"very impressive"**.
- **Hardware & License Bounds:** Compute requirement is extreme without FlashAttention (RTF ~7.8 on T4; ~25 mins compute for 3 mins audio). Prohibitive for full-book batching on budget GPUs. Weights governed by BreezeBlue Non-Commercial License.
- First-party links: [runtime](https://github.com/breezeblue-ai/breeze-tts), [model](https://huggingface.co/BreezeBlue/Breeze-TTS-2).

### 05 September 2026 — Qwen3-TTS 1.7B Base & CustomVoice — **tested; Base monotone, CustomVoice studio path**
- **What was tested:** Base 1.7B zero-shot Arthur clone evaluated on Kaggle Tesla T4 GPU (`davedavedavedavenm/qwen3-breakneck-audition`) on *Breakneck* Chapter 1 (456 words across 17 chunks, 174.00s audio).
- **Capacity & Efficiency:** Measured **RTF 2.57**, peak VRAM **4.05 GB** (3x faster than Breeze 2, half the memory; comfortably fits in budget/free T4s).
- **Listening Verdict:** Dave heard: *"really decent... great voice clone, somewhat lacking some emotion or tone in places, a bit monotone"*.
- **Path Forward:** The Base zero-shot clone faithfully copies acoustic timbre but delivers flat prosody. `Qwen3-TTS-12Hz-1.7B-CustomVoice` (with 9 studio speakers including `ryan`, `aiden`, `uncle_fu`, `vivian`) adds natural-language instruction steering (`instruct`) for expressive narration.
- First-party links: [runtime](https://github.com/QwenLM/Qwen3-TTS), [Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base), [CustomVoice](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice).

### 05 September 2026 — Kokoro 82M (v0.19) CPU — **tested; caesura/prosody ceiling diagnosed**
- **What was tested:** Baseline `bm_george` and 5 best-practice variations (George/Lewis blends, speed adjustments at 0.92x–0.95x) on Zorin CPU on *Breakneck* Chapter 1.
- **Listening Verdict:** Dave heard: *"decent, a little stilted... pacing is super weird? 'rug... shops' in almost all of them. like, a weird pause? the fable voice sounds so robotic, the other kokoro voices are better but sound stilted"*.
- **Diagnosis:** StyleTTS2 82M lacks an autoregressive language model backbone. `espeak-ng` phonemizer inserts caesuras at compound noun boundaries. Speed adjustments and voice blending soften phonetic edges but cannot fix semantic prosody. Kokoro remains a fast preview tool (RTF 0.32 on CPU), not an audiobook production engine.

### 27 August 2026 — Sopro v2 (sopro-v2-turbo) — **tested and rejected by ear**

- **Released:** open-weight code and the `sopro-v2-turbo` checkpoint landed 25 August 2026, with active stream-gate hardening commits on 27 August. Code and model weights are Apache-2.0; commercial audiobook use is permitted without a separate licence.
- **What is new:** a 120M-parameter lightweight voice-cloning TTS family — zero-shot cloning from 5–20 s reference audio, streaming (~300 ms time-to-first-audio on a laptop CPU) and offline synthesis across English, European Portuguese, French and German. Upstream reports 0.24 RTF offline and 0.21 RTF streaming on an M3 CPU, 0.07 RTF on H100.
- **Runtime:** CPU-first — ONNX demo, CUDA auto-detect, defaults to CPU on macOS, ~120M params (F32). No published x86/Zorin CPU RTF/RSS, quantised/GGUF route, or Kaggle T4 figure.
- **Long-form evidence:** none published. The streaming path (chunked attention + causal vocoder) is explicitly not bit-exact with the offline path, so joins/pacing for sustained narration are unverified; mixed-language text is a noted weak spot.
- **Project relevance:** a permissive, CPU-runnable, English-capable open-weight model with cloning is a credible local audition lead and sits closer to the project's free-local-CPU default than the non-commercial Breeze TTS 2, but it lacks the long-form/authentic-accent evidence needed to displace Nano/Beatrice or Qwen3-TTS.
- **Project result, 28 August:** the bounded CPU gate ran on the hard-text corpus with the authentic Arthur reference, four threads, offline path, whole passage in one call. Measured **RTF 0.945 fp32 / 0.963 int8** on a Ryzen 9 8945HS — faster than real time on x86 CPU, and int8 is marginally slower, so quantisation buys nothing here. Peak working set 954 MiB. Structural ASR covered the complete passage in both arms (WER 0.115 / 0.110), including the WTO/EU/supply-chain tail that ZONOS2 lost; divergences are number-format and acronym only. Exact MP3s sent to Dave; **voice, accent, pacing and joins are not yet judged.**
- **Correction, 28 August:** those first arms ran at `temperature=0.7`, a value copied from the Audio8 harness and documented nowhere by Sopro, whose own default is **0.8**. They were not default renders. Re-run at upstream defaults with Dave's chosen **Beatrice** reference: **RTF 0.738**, 1,031 MiB peak working set. A `steps 16` arm (solver default is 2) has identical duration to the millisecond — `steps` drives only the acoustic decoder — so it is a clean A/B for whether the fast default costs quality; it measures RTF 1.622.
- **Verdict, 28 August:** Dave heard the Beatrice default and `steps 16` arms and rejected both — not good enough. Raising solver steps did not change it, and both arms share one token stream, so the acoustic decoder was not the limitation. Not an application engine, no longer gate. See `DECISIONS.md`.
- **Structural limit:** Sopro ships **no native voices**. `--ref` is a required argument and the model repository contains no voice profiles, so it cannot be auditioned on native supported voices at all. It is cloning-only by construction, and every render needs a reference chosen by Dave.

Sources: [runtime/code](https://github.com/samuel-vitorino/sopro), [weights/model card](https://huggingface.co/samuel-vitorino/sopro-v2-turbo), [blog](https://research.haloneuro.ai/posts/sopro-v2).

### 26 August 2026 — Breeze TTS 2 — **watch (Update 2026-09-05: tested; see Watch log above)**

- **Released:** official PyTorch inference code and usable model weights landed on 25 August 2026. Code is Apache-2.0, but the weights, derivatives and self-hosted outputs use the BreezeBlue Research and Non-Commercial License; commercial audiobooks require separate written permission.
- **What is new:** a bilingual English/Chinese open-weight model with reference-based voice cloning/direction, reference-free voice design, natural-language pace/style control, inline vocal events and streaming inference. The shipped checkpoint components total about 7.65 GB (7.12 GiB).
- **Runtime:** upstream reports about 7.7 GiB VRAM in eager mode and recommends a 12 GB CUDA GPU; its 0.32 RTF and sub-40 ms first-audio figures are H100 fast-path measurements. There is no CPU, ONNX/GGUF, quantised or T4/Kaggle result.
- **Long-form evidence:** upstream positions it for real-time interaction and publishes no chapter/audiobook test, speaker-drift result, pronunciation/custom-lexicon control or authentic regional-English validation. The default generation limit is 750 audio tokens, so sustained narration still needs verified segmentation and joins.
- **Project relevance:** the cloning plus natural-language pacing control and strong published short-form quality make it a credible free-GPU audition lead, but the non-commercial output restriction and missing long-form/T4 evidence prevent production use or displacement of Qwen3-TTS.
- **Recommended next step:** watch for first-party long-form/identity evidence or a measured T4 run; only then attempt one bounded Kaggle short gate against Qwen3-TTS and the hard-text corpus.

Sources: [official runtime/code](https://github.com/breezeblue-ai/breeze-tts), [weights/model card](https://huggingface.co/BreezeBlue/Breeze-TTS-2), [exact model licence](https://huggingface.co/BreezeBlue/Breeze-TTS-2/blob/main/LICENSE).

### 25 August 2026 — LoudKit 0.1.0 / loudr-1 — **tested and rejected by ear**

- **Released:** the public 0.1.0 code and completed `loudr-1` model bundle landed on 25 August 2026. Code and weights are Apache-2.0; the model is derived from MIT-licensed Chatterbox and includes full component/voice provenance.
- **What changed:** this is a new local inference engine and checkpoint package rather than a new architecture: PyTorch, ONNX Runtime and CoreML, five SDKs, 20 managed voices across ten languages, and cloning from roughly ten seconds of permitted audio.
- **Runtime:** synthesis-only downloads are 750 MB for PyTorch, 2.60 GB for ONNX and 1.16 GB for CoreML. First-party end-to-end measurements report 1.21× realtime on an Apple M3 Pro ONNX CPU versus 0.33× for PyTorch CPU; no x86/Zorin CPU result is published.
- **Long-form evidence:** passages are windowed at about ten seconds; six-token carry-over reduces measured join pitch restart from about 74 Hz to about 7 Hz, and tail detectors target hallucinations. Upstream still warns that joins can be audible and difficult punctuation, numbers and abbreviations can mispronounce or alter prosody. No authentic British/Irish/Australian/South-African or chapter-length listening result is published.
- **Project relevance:** the ONNX CPU path, explicit join work, cloning and permissive licence could make this Chatterbox-derived route materially more practical than the previously evaluated variants, but its own limitations hit the project's hard-text and audiobook gates. It does not displace Nano/Beatrice without listening.
- **Project result, 28 August:** the bounded CPU gate ran the cloned Arthur path on the hard-text corpus, four threads, whole passage in one `synthesize_long` call. **ONNX RTF 1.177** (2,946 MiB peak working set); the PyTorch CPU reference control measured **RTF 7.564** and is unusable for books regardless of quality. Both arms rendered 13 windows and **both dropped the same sentence** — “Rivals — Huawei, Xiaomi, Samsung — circle constantly.” Because the two backends run different precisions and therefore different token streams, a shared omission points at the model or its windowing rather than a runtime bug. Upstream's own detectors set `hit_token_cap` in both arms with chunks running to the full 255-token cap, and three to four chunks report a trimmed `ended_tail`; `suspect` is false. ASR establishes gross omission only, not cause.
- **Also material:** no shipped English voice is British. The roster lists `joe` and `kathleen` as the only English profiles, both CC0 OHF-Voice donations, so the managed-voice route cannot clear the authentic-accent gate and only the cloned path is project-relevant.
- **Correction, 28 August:** the earlier claim that the shared omission “points at the model or its windowing” was **wrong and untested**. `SamplingConfig.max_new_tokens` and `WindowConfig.max_speech_tokens` both default to 255. Raising both to 512 on the PyTorch path clears `hit_token_cap` and returns **all 13 chunks `clean`** with no trimmed tails (75.28 s vs 73.68 s). The omission was the default window, not a model defect.
- **The fix is unavailable on the fast path.** Raising the cap on ONNX is refused: the exported graphs are static at query 255 / prompt 238, and upstream instructs re-exporting the graphs rather than reframing. PyTorch accepts the wider window at RTF 6.96, which is not a book path. LoudKit at 255 tokens trims tails; escaping that means re-exporting ONNX graphs.
- **Native voices, 28 August:** `joe` and `kathleen`, the only English profiles, rendered at upstream defaults on ONNX CPU — RTF 1.261 / 1.263, ~3.2–3.3 GiB peak working set. An earlier arm cloned Arthur without being asked and skipped every shipped voice on the harness's own accent judgement; both were corrected.
- **Verdict, 28 August:** Dave heard the native `joe` and `kathleen` arms and the earlier cloned arms and rejected all of them — not good enough. Not an application engine, no longer gate. See `DECISIONS.md`.

Sources: [runtime/code](https://github.com/loudreader/loudkit), [weights/model card](https://huggingface.co/loudreader/loudr-1), [voice samples](https://loudreader.github.io/loudkit/demo/).

### 23 August 2026 — MOSS Voice-Acting 4.55B SFT — **watch**

- **Released:** 23 August 2026. CC-BY-4.0 full checkpoint with model code embedded in the Hugging Face repository; commercial reuse is permitted with attribution. It derives from the Apache-2.0 MOSS voice-acting v2 base.
- **What changed:** unlike yesterday's per-voice LoRAs, all 4.13B parameters were fine-tuned over 3,147,802 English/German utterances for three epochs, mixing synthetic voice profiles with real speech.
- **Evidence:** held-out token loss improved monotonically from 4.7076 to 4.6314 on both constituent datasets, but upstream explicitly says this is not a listening-quality result; speaker similarity was not re-measured.
- **Runtime:** the shipped BF16 checkpoint is 8.26 GB and the official example is CUDA-only. No quantised/ONNX/GGUF route, safe Kaggle VRAM figure, CPU result or audiobook-length benchmark is published.
- **Project relevance:** a full model update could alter the prior MOSS voice/prosody verdict more than packaging changes, but there is still no evidence that joins, pacing, drift, pronunciation or authentic regional English improve. It does not yet justify replacing Qwen3-TTS or reopening a project test.
- **Recommended next step:** watch for first-party or independent long-form A/B audio and measured inference requirements; only then run one bounded Kaggle comparison against the rejected MOSS sample and Qwen3-TTS.

Source: [weights, model card, training and validation details](https://huggingface.co/laion/moss-tts-local-transformer-4.55b-voice-acting-v2-sft).

### 22 August 2026 — MOSS voice-profile LoRAs (500 voices) — **watch**

- **Released:** 22 August 2026. CC-BY-4.0 adapters with shipped weights, per-voice reference audio/profile metadata and a PEFT quickstart; commercial reuse is permitted with attribution.
- **What changed:** 500 rank-4 adapters (about 34.4 MB each; 17.36 GB for the complete set) target fixed synthetic speaker identities and prosodic behaviour on the 4.55B `moss-tts-local` voice-acting base.
- **Evidence:** all 500 improve held-out loss over the frozen base (median 0.1571 nats), but this is not perceptual or long-form evidence. The card says roughly 96% of adapter capacity affects the semantic/prosodic transformer; timbre still depends substantially on the reference clip.
- **Important limits:** English/German only, no published audiobook-length listening, regional-accent validation, RTF/VRAM reduction or demonstrated joins/pacing fix. The 4.55B base remains GPU-oriented; downloading one adapter avoids the 17.36 GB bundle but not the base-model cost.
- **Project relevance:** this directly targets speaker identity/prosody, so it is more material than prior MOSS packaging/GGUF updates, but it does not yet reverse the project's heard MOSS rejection.
- **Recommended next step:** watch for independent long-form samples or a first-party chapter/identity benchmark; only then run one bounded Kaggle comparison against the existing rejected MOSS sample and Qwen3-TTS.

Source: [weights, model card and quickstart](https://huggingface.co/laion/moss-voice-profile-loras-500).

### 20 August 2026 — Scylla's Band v2 — **tested; reject**

- **Released:** 19 August 2026. Apache-2.0 runtime and weights; commercial use permitted. Training data is not distributed.
- **Deployment:** first-party ONNX Runtime and LiteRT bundles. Verified model-repository totals are **296.9 MiB for ONNX INT8** and **470.2 MiB for ONNX FP32**.
- **Capabilities:** managed ten-voice system, long-form planning/chunking, tagged dialogue, affect controls, pronunciation overrides/G2P assets, and public language IDs including `en_gb`.
- **Important limits:** managed voices rather than arbitrary cloning; each voice has one declared English dialect; British labels and synthetic-training claims are not listening evidence. Upstream itself warns of possible timing/voice drift at stronger conditioning.
- **Project result, 22 August:** Ink rendered at RTF 0.379 INT8 and 0.626 FP32 on four CPU threads. Dave found both robotic, emotionless and effectively one long sentence despite acceptable pronunciation. The FP32 control reproduces the failure, so quantisation is not the material explanation.
- **Decision:** stop at the short gate; do not integrate or render a longer Scylla sample.

Sources: [weights/model card](https://huggingface.co/spybyscript/scyllasbandv2), [runtime](https://github.com/lowkeytea/scyllasband), [samples](https://lowkeytea.github.io/scyllasband/).

## Future finding template

Append newest entries at the top of **Watch log** without altering settled project documents:

```markdown
### YYYY-MM-DD — Model/version — **test | watch | skip**
- What is materially new
- Exact code/weight licence and commercial boundary
- Runtime/model size and honest CPU/GPU evidence
- Long-form, accent, cloning and pronunciation evidence
- Why it changes—or does not change—the current project verdict
- One bounded next test, if justified
- First-party links
```

<!-- TTS_WATCH_SECTION_END -->
