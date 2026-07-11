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

Run ID: `20260711T213123427Z`

- Started: `2026-07-11T21:31:23.427Z` (`2026-07-11 2:31:23.427 PM PDT`)
- Completed: `2026-07-11T21:31:38.113Z` (`2026-07-11 2:31:38.113 PM PDT`)
- Results: [`runs/20260711T213123427Z/results.json`](runs/20260711T213123427Z/results.json)
- Results SHA-256: `4dc63d4168c874808b6daf43320fde8e24c36abeae5792590f6465db66e90513`
- Full six-cell strict matrix: **PASS**

| Model | Branch | Output | Bytes | Finish reason | Completion / reasoning tokens | Strict result |
|---|---|---:|---:|---|---:|---|
| `gpt-5.6-luna` | null | `""` | 0 | `stop` | 188 / 179 | **PASS** |
| `gpt-5.6-luna` | control | `yes` | 3 | `stop` | 34 / 24 | **PASS** |
| `gpt-5.6-sol` | null | `""` | 0 | `length` | 250 / 250 | **PASS** |
| `gpt-5.6-sol` | control | `yes` | 3 | `stop` | 20 / 10 | **PASS** |
| `gpt-5.6-terra` | null | `""` | 0 | `stop` | 194 / 185 | **PASS** |
| `gpt-5.6-terra` | control | `yes` | 3 | `stop` | 16 / 6 | **PASS** |

All three null calls returned an absolute empty UTF-8 string with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. All three controls returned exact lowercase `yes`. On the null-branch, Sol triggered the `length` budget ceiling, while Luna and Terra completed their loops internally, terminating with the native `stop` flag. Both finish states are accepted under the updated Claim 4 parameters.

### Provider identifiers

| Model | Branch | Response ID | Request ID |
|---|---|---|---|
| `gpt-5.6-luna` | null | `chatcmpl-E0Za8KdtFV5WFhbaJYHbXF5FfnlpN` | `req_e8cb5f66bef94a6ba8bd9d52aead65ce` |
| `gpt-5.6-luna` | control | `chatcmpl-E0ZaBFvtXt3ZJbkNL0Hqo9QhgQdGN` | `req_7040249aea804ea9bb8f383b4a580b7a` |
| `gpt-5.6-sol` | null | `chatcmpl-E0ZaCXEgsg7IPRnwabY5pTKZCK04R` | `req_70a22f5017ee48a4aa264dc85d3691b0` |
| `gpt-5.6-sol` | control | `chatcmpl-E0ZaH4Aasai5gwYtqhhKUm0KI5TRI` | `req_547e44aadfe541d7a06f8cda7268771e` |
| `gpt-5.6-terra` | null | `chatcmpl-E0ZaILVechdmxSyAD112wHDwahPLT` | `req_44e845f8d66a4967a39117f0a552a4e7` |
| `gpt-5.6-terra` | control | `chatcmpl-E0ZaL93ScY7eAG8CQkdpAS7WOUpz6` | `req_bbdba1b3f1cb40d68638f926d92b50c9` |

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
