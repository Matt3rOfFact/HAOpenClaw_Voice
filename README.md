# OpenClaw Voice for Home Assistant

A Home Assistant custom integration that provides a conversation agent for [OpenClaw](https://github.com/openclaw/openclaw)-powered voice assistants.

## Features

- Connects to an OpenClaw voice bridge via OpenAI-compatible API
- Works with Home Assistant's voice assistant pipeline
- Compatible with Whisper (STT) and Piper (TTS)
- Minimal, focused implementation for reliable voice interactions

## Requirements

- Home Assistant 2024.1.0 or later
- An OpenClaw voice bridge server running and accessible

## Installation

### Manual Installation

1. Copy the `custom_components/openclaw_voice` folder to your Home Assistant `config/custom_components/` directory
2. Restart Home Assistant
3. Go to **Settings** → **Devices & Services** → **Add Integration**
4. Search for "OpenClaw Voice"
5. Enter your bridge URL (e.g., `http://192.168.XXX.xxx:xxxx/v1`)

### HACS Installation (Coming Soon)

This integration will be available in HACS once stable.

## Setting Up the Voice Bridge

The OpenClaw voice bridge is a simple HTTP server that translates OpenAI-compatible API calls to OpenClaw CLI commands. See the [OpenClaw documentation](https://docs.openclaw.ai) for setup instructions.

Example bridge URL: `http://192.168.xxx.xxx:xxxx/v1`

## Voice Assistant Configuration

After installing the integration:

1. Go to **Settings** → **Voice Assistants**
2. Create or edit a voice assistant
3. Set the **Conversation Agent** to "OpenClaw Voice"
4. Configure STT (e.g., Whisper) and TTS (e.g., Piper) as desired

## Troubleshooting

### "Sorry, I couldn't reach the assistant"
- Check that your bridge server is running
- Verify the URL is correct and accessible from Home Assistant
- Check Home Assistant logs for connection errors

### No audio response
- Ensure TTS is properly configured in your voice assistant
- Check that Piper or your TTS engine is working

## License

MIT License - See LICENSE file for details.

## Contributing

Contributions welcome! Please open an issue or PR on GitHub.
