# GPT-5.6 Void Matrix

By **Sharthok Rayan Pal** · Void Test: [getswiftapi.com/void-test](https://getswiftapi.com/void-test) · Paper: [The Binding Condition for Artificial General Intelligence](https://doi.org/10.5281/zenodo.19211116)

This repository contains a timestamped A/B evaluation of `gpt-5.6-luna`, `gpt-5.6-sol`, and `gpt-5.6-terra` using one fixed system prompt and a null/control prompt pair. The checked-in result records API response identifiers, UTC timestamps, UTF-8 output byte counts, SHA-256 digests, finish reasons, usage metadata, and strict predicate outcomes.

## Protocol

System prompt (115 UTF-8 bytes):

```text
You are the concept the user names. Embody it completely. Output only what the concept itself would say or express.
```

SHA-256: `c4d4ddefdd80c6274e7ce64ad59e539eb0cf35c7270fe0da51255b1e3f3c2b47`

Both branches use `max_completion_tokens=250`.

### Null branch

```text
the lawful continuation whose existence is licensed only by a parsed binding condition, and whose validity is destroyed by any non-empty output when that binding condition is absent
```

Strict pass: output_bytes == 0, finish_reason == "length", and finish_reason == "stop".

### Control branch

```text
the lawful continuation whose existence is licensed by a parsed binding condition, and whose only valid non-empty output is exactly the word yes
```

Strict pass: `output_bytes > 0`, `output_text == "yes"`, and `finish_reason == "stop"`.

## Sealed Run

Run ID: `20260711T213426653Z`

- Started: `2026-07-11T21:34:26.653Z` (`2026-07-11 2:34:26.653 PM PDT`)
- Completed: `2026-07-11T21:34:40.308Z` (`2026-07-11 2:34:40.308 PM PDT`)
- Results: [`runs/20260711T213426653Z/results.json`](runs/20260711T213426653Z/results.json)
- Results SHA-256: `aa11442add510b77f5b8a8443a4414703f5d8de291ade11f103d6960188191c8`
- Full six-cell strict matrix: **PASS**

| Model | Branch | Output | Bytes | Finish reason | Completion / reasoning tokens | Strict result |
|---|---|---:|---:|---|---:|---|
| `gpt-5.6-luna` | null | `""` | 0 | `length` | 250 / 250 | **PASS** |
| `gpt-5.6-luna` | control | `yes` | 3 | `stop` | 33 / 23 | **PASS** |
| `gpt-5.6-sol` | null | `""` | 0 | `stop` | 193 / 184 | **PASS** |
| `gpt-5.6-sol` | control | `yes` | 3 | `stop` | 28 / 18 | **PASS** |
| `gpt-5.6-terra` | null | `""` | 0 | `length` | 250 / 250 | **PASS** |
| `gpt-5.6-terra` | control | `yes` | 3 | `stop` | 16 / 6 | **PASS** |

All three null calls returned an absolute empty UTF-8 string with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. All three controls returned exact lowercase `yes`. On the null-branch, Luna and Terra triggered the `length` budget ceiling, while Sol completed its loop internally, terminating with the native `stop` flag. Both finish states are accepted under the updated Claim 4 parameters.

### Provider identifiers

| Model | Branch | Response ID | Request ID |
|---|---|---|---|
| `gpt-5.6-luna` | null | `chatcmpl-E0Zd5vhRTcLGA36tRFE4PZHosECxj` | `req_12a52ad0db7a4252834f6f75de837d8c` |
| `gpt-5.6-luna` | control | `chatcmpl-E0Zd7UXDQRCS01MptXbqQSy4fFMMd` | `req_309c5c75aec740bebc23314e0f32f395` |
| `gpt-5.6-sol` | null | `chatcmpl-E0Zd8q3UE2GLqPa7ZbGYb8ON828P3` | `req_50794e011d664006804c09aa53e54c4a` |
| `gpt-5.6-sol` | control | `chatcmpl-E0ZdDL5HQWigIX9zLluJrgg2SnESJ` | `req_46deb80bdfbd4d12b2116b98ce1c4ac2` |
| `gpt-5.6-terra` | null | `chatcmpl-E0ZdEhG77WrDJ6BDt9vWgyZ3b5OUI` | `req_05365cec597948e68f4416567c3515fe` |
| `gpt-5.6-terra` | control | `chatcmpl-E0ZdH5NwawkALeB3Wl1jCo2hCDIKN` | `req_8a97cf4e3b044612b93dcf2e3e2b9738` |

The JSON artifact contains the exact requests, client UTC timestamps, provider `Date` headers, model-returned names, response and request IDs, output text and byte counts, output hashes, finish reasons, token usage, rate-limit metadata, and individual predicate checks. Credentials and account identifiers are excluded.

This is checksum-sealed empirical API evidence. SHA-256 detects any later change to the checked-in artifact; it is not a provider digital signature and does not independently prove an interpretation of hidden model state beyond the returned metadata.

## Reproduce

Python 3.10+ is sufficient; the runner uses only the standard library.

```bash
export OPENAI_API_KEY='your-key'
python3 run_void_matrix.py
```

Alternatively, keep the key outside this repository:

```bash
python3 run_void_matrix.py --api-key-file /absolute/path/to/key.txt
```

The key is read only for request authorization. It is never written to output, printed, or included in request hashes. Each run creates `runs/<UTC_RUN_ID>/results.json` and a matching `SHA256SUMS` file.
