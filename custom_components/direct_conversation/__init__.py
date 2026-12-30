"""Custom integration to integrate direct_conversation with Home Assistant."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from . import hot_reload

from .api import ConversationApiClient
from .const import (
    DOMAIN,
    CONF_BASE_URL,
    CONF_API_KEY,
    CONF_TIMEOUT,
    CONF_VERIFY_SSL,
    CONF_HEADERS,
    CONF_PROVIDER,
    DEFAULT_TIMEOUT,
    DEFAULT_VERIFY_SSL,
)
from .coordinator import ConversationDataUpdateCoordinator
from .exceptions import ApiClientError

PLATFORMS = (
    Platform.CONVERSATION,
    getattr(Platform, "AI_TASK", "ai_task"),
)


# https://developers.home-assistant.io/docs/config_entries_index/#setting-up-an-entry
async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Provider conversation using UI."""
    hot_reload.async_register(hass)
    client = ConversationApiClient(
        provider=entry.data[CONF_PROVIDER],
        base_url=entry.data[CONF_BASE_URL],
        api_key=entry.data[CONF_API_KEY],
        timeout=entry.options.get(CONF_TIMEOUT, DEFAULT_TIMEOUT),
        session=async_get_clientsession(hass),
        verify_ssl=entry.options.get(CONF_VERIFY_SSL, DEFAULT_VERIFY_SSL),
        extra_headers=entry.data.get(CONF_HEADERS),
    )

    coordinator = ConversationDataUpdateCoordinator(hass, client)
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator
    # https://developers.home-assistant.io/docs/integration_fetching_data#coordinated-single-api-poll-for-data-for-all-entities
    await coordinator.async_config_entry_first_refresh()

    try:
        response = await client.async_get_heartbeat()
        if not response:
            raise ApiClientError("Invalid Provider server")
    except ApiClientError as err:
        raise ConfigEntryNotReady(err) from err

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    await hot_reload.async_setup_entry_done(hass)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload direct conversation."""
    if ok := await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
#        if not await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
#            return False
        if DOMAIN in hass.data:
            hass.data[DOMAIN].pop(entry.entry_id, None)
            if not hass.data[DOMAIN]:
                hass.data.pop(DOMAIN)
        hot_reload.unload_entry_done(hass, entry)
    return ok


async def async_reload_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Reload direct conversation."""
    await async_unload_entry(hass, entry)
    await async_setup_entry(hass, entry)
