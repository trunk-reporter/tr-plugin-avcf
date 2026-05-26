# AGENTS.md

This file provides guidance to Codex and other coding agents when working in `tr-plugin-avcf`.

## What This Project Is

Trunk Recorder plugin that wraps analog call recordings and metadata into AVCF files, the analog companion to DVCF. It should only process analog recordings by default.

## Core Files

- `AVCF_SPEC.md` — AVCF / SSSP v2 container format.
- `README.md` — build and plugin configuration examples.

## Build Context

This builds as a Trunk Recorder `user_plugins` plugin with local plugins enabled:

```bash
cmake -B build -DUSE_LOCAL_PLUGINS=ON
cmake --build build -j$(nproc)
```

Run these from a Trunk Recorder build tree where this repo is checked out under `user_plugins/mqtt_avcf`.

## Change Guidance

- Preserve AVCF message order: `CALL_START`, `AUDIO_DATA`, `CALL_METADATA`, `CALL_END`.
- Treat missing or ambiguous `audio_type` conservatively when `analog_only` is enabled; digital calls must not be wrapped as AVCF.
- Keep audio payloads opaque; do not transcode unless a task explicitly asks for it.
