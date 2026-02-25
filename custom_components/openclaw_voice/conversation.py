"""Conversation agent for OpenClaw Voice.

This module provides a Home Assistant conversation agent that communicates
with an OpenClaw voice bridge using the OpenAI-compatible API format.
"""
import aiohttp
import logging
from typing import Literal

from homeassistant.components.conversation import (
    ConversationEntity,
    ConversationInput,
    ConversationResult,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_URL, MATCH_ALL
from homeassistant.core import HomeAssistant
from homeassistant.helpers import intent
from homeassistant.helpers.entity_platform import AddEntitiesCallback

DOMAIN = "openclaw_voice"
_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up OpenClaw Voice conversation entity."""
    async_add_entities([OpenClawVoiceAgent(hass, entry)])


class OpenClawVoiceAgent(ConversationEntity):
    """OpenClaw Voice conversation agent.
    
    This agent forwards voice/text input to an OpenClaw voice bridge
    and returns the response for TTS playback.
    """

    _attr_has_entity_name = True
    _attr_name = None

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize the conversation agent."""
        self.hass = hass
        self.entry = entry
        self._url = entry.data[CONF_URL]
        self._attr_unique_id = entry.entry_id
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.entry_id)},
            "name": "OpenClaw Voice",
            "manufacturer": "OpenClaw",
            "model": "Voice Bridge",
        }

    @property
    def supported_languages(self) -> list[str] | Literal["*"]:
        """Return supported languages."""
        return MATCH_ALL

    async def async_process(
        self, user_input: ConversationInput
    ) -> ConversationResult:
        """Process a conversation turn."""
        _LOGGER.debug("Processing: %s", user_input.text)
        
        response_text = await self._call_bridge(user_input.text)
        
        _LOGGER.debug("Response: %s", response_text[:100] if response_text else None)
        
        intent_response = intent.IntentResponse(language=user_input.language)
        intent_response.async_set_speech(response_text)

        return ConversationResult(
            response=intent_response,
            conversation_id=user_input.conversation_id,
        )

    async def _call_bridge(self, message: str) -> str:
        """Call the OpenClaw voice bridge.
        
        Args:
            message: The user's input text.
            
        Returns:
            The assistant's response text.
        """
        try:
            async with aiohttp.ClientSession() as session:
                payload = {
                    "model": "openclaw",
                    "messages": [{"role": "user", "content": message}]
                }
                async with session.post(
                    f"{self._url}/chat/completions",
                    json=payload,
                    timeout=aiohttp.ClientTimeout(total=120)
                ) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data["choices"][0]["message"]["content"]
                    else:
                        _LOGGER.error(
                            "Bridge returned status %s: %s",
                            resp.status,
                            await resp.text()
                        )
                        return "Sorry, I couldn't reach the assistant."
        except aiohttp.ClientError as err:
            _LOGGER.error("Connection error: %s", err)
            return "Sorry, I couldn't connect to the assistant."
        except Exception as err:
            _LOGGER.exception("Unexpected error calling bridge: %s", err)
            return "Sorry, something went wrong."
