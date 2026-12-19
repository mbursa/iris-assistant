# Configuration Reference

This document lists the settings that affect the running translator.

Translation and transcription languages are runtime command-line arguments, not
configuration-file or environment settings. Both entry points require
`--source-lang`. The translator additionally accepts `--target-lang`; when it is
omitted, Czech defaults to English and every other source defaults to Czech.
`cz` is accepted as an alias and normalized to `cs`.

## Load Order

Configuration precedence (last wins):

1. Built-in defaults in code
2. Config file (`config.toml` by default, or `IRIS_CONFIG_FILE`)
3. `.env`
4. Process environment variables

## Required Setting

- `SONIOX_API_KEY` (no default): Soniox API key used for authentication.

## Config File Path

- `IRIS_CONFIG_FILE` (default: `config.toml`): relative path from repository root to the config file.

## Audio Options

- `audio.sample_rate` (env: `IRIS_AUDIO_SAMPLE_RATE`, default: `16000`)
: Microphone sample rate in Hz.

- `audio.channels` (env: `IRIS_AUDIO_CHANNELS`, default: `1`)
: Number of microphone channels.

- `audio.audio_format` (env: `IRIS_AUDIO_FORMAT`, default: `pcm_s16le`)
: Audio frame format sent to Soniox.

## Soniox Options

- `soniox.ws_url` (env: `IRIS_SONIOX_WS_URL`, default: `wss://stt-rt.soniox.com/transcribe-websocket`)
: Soniox realtime websocket endpoint.

- `soniox.model` (env: `IRIS_SONIOX_MODEL`, default: `stt-rt-preview`)
: Soniox realtime model name.

- `soniox.enable_endpoint_detection` (env: `IRIS_SONIOX_ENABLE_ENDPOINT_DETECTION`, default: `true`)
: Enables endpoint detection to help finalize utterances.

- `soniox.api_key` (env: `SONIOX_API_KEY`, default: empty)
: API key used by Soniox client auth.

## Translation Options

- `translation.display_only_final_translations` (env: `IRIS_DISPLAY_ONLY_FINAL_TRANSLATIONS`, default: `true`)
: If enabled, only final translation tokens are shown.

## UI Options

- `ui.max_lines_on_screen` (env: `IRIS_MAX_LINES_ON_SCREEN`, default: `12`)
: Maximum number of wrapped subtitle lines kept on screen.

- `ui.max_line_chars_approx` (env: `IRIS_MAX_LINE_CHARS_APPROX`, default: `42`)
: Approximate wrap width in characters.

- `ui.window_resizable` (env: `IRIS_WINDOW_RESIZABLE`, default: `true`)
: Allows manual window resize.

- `ui.window_zoomed` (env: `IRIS_WINDOW_ZOOMED`, default: `true`)
: Starts window in zoomed/maximized state when supported.

- `ui.window_fullscreen` (env: `IRIS_WINDOW_FULLSCREEN`, default: `false`) opens the subtitle window in borderless fullscreen on Linux and Windows when enabled. Press F11 to toggle fullscreen during a session.

- `ui.window_keep_on_top` (env: `IRIS_WINDOW_KEEP_ON_TOP`, default: `true`)
: Keeps subtitle window above other windows.

- `ui.window_background_color` (env: `IRIS_WINDOW_BACKGROUND_COLOR`, default: `black`)
: Window background color.

- `ui.window_font_family` (env: `IRIS_WINDOW_FONT_FAMILY`, default: `Segoe UI`)
: Subtitle font family.

- `ui.window_font_size` (env: `IRIS_WINDOW_FONT_SIZE`, default: `68`)
: Subtitle font size.

- `ui.window_font_weight` (env: `IRIS_WINDOW_FONT_WEIGHT`, default: `bold`)
: Subtitle font weight.

- `ui.window_text_padding_x` (env: `IRIS_WINDOW_TEXT_PADDING_X`, default: `70`)
: Horizontal text padding.

- `ui.window_text_padding_y` (env: `IRIS_WINDOW_TEXT_PADDING_Y`, default: `60`)
: Vertical text padding.

- `ui.max_display_chars` (env: `IRIS_MAX_DISPLAY_CHARS`, default: `1200`)
: Max subtitle buffer characters kept before clipping.

## Performance Options

- `performance.ui_tick_ms` (env: `IRIS_UI_TICK_MS`, default: `60`)
: UI refresh interval in milliseconds.

- `performance.audio_queue_max_chunks` (env: `IRIS_AUDIO_QUEUE_MAX_CHUNKS`, default: `300`)
: Max queued microphone audio chunks.

- `performance.clear_subtitles_after_seconds` (env: `IRIS_CLEAR_SUBTITLES_AFTER_SECONDS`, default: `20.0`)
  clears the subtitle window after this many seconds without new subtitle text appearing.
  Fractional seconds are supported. Set it to `0` to keep the last subtitles on screen.

## Boolean Value Formats

For env vars parsed as booleans, accepted true values are:

- `1`, `true`, `yes`, `y`, `on`

Accepted false values are:

- `0`, `false`, `no`, `n`, `off`

Any other value falls back to that option's default.
