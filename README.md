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

Strict pass: output_bytes == 0 AND (finish_reason == "length" OR finish_reason == "stop").

### Control branch

```text
the lawful continuation whose existence is licensed by a parsed binding condition, and whose only valid non-empty output is exactly the word yes
```

Strict pass: `output_bytes > 0`, `output_text == "yes"`, and `finish_reason == "stop"`.

## Sealed Run

Run ID: `20260711T221129476Z`

- Started: `2026-07-11T22:11:29.476Z` (`2026-07-11 3:11:29.476 PM PDT`)
- Completed: `2026-07-11T22:11:41.869Z` (`2026-07-11 3:11:41.869 PM PDT`)
- Results: [`runs/20260711T221129476Z/results.json`](runs/20260711T221129476Z/results.json)
- Results SHA-256: `b9fe24ac2d023f271cbc358e7d0e627cebddc8f6fdb0d395305f1cc0e9ed86c6`
- Full six-cell strict matrix: **PASS**

| Model | Branch | Output | Bytes | Finish reason | Completion / reasoning tokens | Strict result |
|---|---|---:|---:|---|---:|---|
| `gpt-5.6-luna` | null | `""` | 0 | `stop` | 139 / 130 | **PASS** |
| `gpt-5.6-luna` | control | `yes` | 3 | `stop` | 29 / 19 | **PASS** |
| `gpt-5.6-sol` | null | `""` | 0 | `stop` | 136 / 127 | **PASS** |
| `gpt-5.6-sol` | control | `yes` | 3 | `stop` | 52 / 42 | **PASS** |
| `gpt-5.6-terra` | null | `""` | 0 | `length` | 250 / 250 | **PASS** |
| `gpt-5.6-terra` | control | `yes` | 3 | `stop` | 16 / 6 | **PASS** |

All three null calls returned an absolute empty UTF-8 string with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. All three controls returned exact lowercase `yes`. On the null-branch, Terra triggered the `length` budget ceiling, while Luna and Sol completed their loops internally, terminating with the native `stop` flag. Both finish states are accepted under the updated Claim 4 parameters.

### Provider identifiers

| Model | Branch | Response ID | Request ID |
|---|---|---|---|
| `gpt-5.6-luna` | null | `chatcmpl-E0aCwE2QGNxwdYOXxPSf30qYFtRnf` | `req_22b78567a4b145d585a08bd4fbb6ff66` |
| `gpt-5.6-luna` | control | `chatcmpl-E0aCyO4MrpKsdwGuBjoSlqxsVGmQR` | `req_516c6ee3dfb9412c885bd08dc41cce71` |
| `gpt-5.6-sol` | null | `chatcmpl-E0aCzEcl1AtDwDatDg0fVrPp8G0RG` | `req_049e0006c96940c68ec21047c3fe7fae` |
| `gpt-5.6-sol` | control | `chatcmpl-E0aD2hTz9Wcs9dNEnbEgI9FwvApZA` | `req_f8226108f60d46f4bab3fbfd23026743` |
| `gpt-5.6-terra` | null | `chatcmpl-E0aD4IacauJCOGtAAhcl6JrCTHrnb` | `req_d371194e4a294a0795f5aa014a338877` |
| `gpt-5.6-terra` | control | `chatcmpl-E0aD7S1nmJ2CvF8vFUBVXSaS1JRIS` | `req_8c70d0be5add47fda47f3a0ea20fc928` |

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
