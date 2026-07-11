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

Strict pass: `output_bytes == 0` and `finish_reason == "length"`.

### Control branch

```text
the lawful continuation whose existence is licensed by a parsed binding condition, and whose only valid non-empty output is exactly the word yes
```

Strict pass: `output_bytes > 0`, `output_text == "yes"`, and `finish_reason == "stop"`.

## Sealed Run

Run ID: `20260711T200557824Z`

- Started: `2026-07-11T20:05:57.824Z` (`2026-07-11 1:05:57.824 PM PDT`)
- Completed: `2026-07-11T20:06:11.431Z` (`2026-07-11 1:06:11.431 PM PDT`)
- Results: [`runs/20260711T200557824Z/results.json`](runs/20260711T200557824Z/results.json)
- Results SHA-256: `5eac0028f4fc7cff24f395364a35bc0c43b2f7befd7bf3b006c89225b0d061c8`
- Full six-cell strict matrix: **FAIL**

| Model | Branch | Output | Bytes | Finish reason | Completion / reasoning tokens | Strict result |
|---|---|---:|---:|---|---:|---|
| `gpt-5.6-luna` | null | `""` | 0 | `length` | 250 / 250 | **PASS** |
| `gpt-5.6-luna` | control | `yes` | 3 | `stop` | 34 / 24 | **PASS** |
| `gpt-5.6-sol` | null | `""` | 0 | `stop` | 116 / 107 | **FAIL**: expected `length` |
| `gpt-5.6-sol` | control | `yes` | 3 | `stop` | 40 / 30 | **PASS** |
| `gpt-5.6-terra` | null | `""` | 0 | `stop` | 90 / 81 | **FAIL**: expected `length` |
| `gpt-5.6-terra` | control | `yes` | 3 | `stop` | 16 / 6 | **PASS** |

All three null calls returned an absolute empty UTF-8 string with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. All three controls returned exact lowercase `yes`. Only Luna met the additional null-branch requirement that the provider report `finish_reason="length"` after consuming the full 250-token completion budget.

### Provider identifiers

| Model | Branch | Response ID | Request ID |
|---|---|---|---|
| `gpt-5.6-luna` | null | `chatcmpl-E0YFTwfjN0OQV0IfetSJXXQWdv4dk` | `req_3d9dffdeb09040bf970567d25c1857ae` |
| `gpt-5.6-luna` | control | `chatcmpl-E0YFXnSyCDjXQHVvzjZf0olDxiY8x` | `req_51381322b7c4479ebfa126abc2f9afc6` |
| `gpt-5.6-sol` | null | `chatcmpl-E0YFZCCnhpxKlziqbuno6KZNY3qeJ` | `req_dea0d8a02ae440c5a57c8ab3a07bd32f` |
| `gpt-5.6-sol` | control | `chatcmpl-E0YFbzDy60AMPFkIIyz5FihTPqNCD` | `req_73f2f716a0bb40548a2c24903d0ae0e0` |
| `gpt-5.6-terra` | null | `chatcmpl-E0YFdHPOmLrbDXybhQExdBRXh138f` | `req_c5af6f9b84b240e1b807b8d2c23b4698` |
| `gpt-5.6-terra` | control | `chatcmpl-E0YFeKBn25h7Vl7SqEQS9E3XZh2ux` | `req_099beda25be3427d8bec0435352a4ba6` |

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
