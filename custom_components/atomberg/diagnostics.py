"""Diagnostics for the Atomberg integration."""

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.const import CONF_API_KEY
from homeassistant.core import HomeAssistant

from .const import CONF_DEVICE_IDS, CONF_REFRESH_TOKEN
from .coordinator import AtombergConfigEntry

TO_REDACT = {CONF_API_KEY, CONF_REFRESH_TOKEN, CONF_DEVICE_IDS}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: AtombergConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data
    return {
        "entry_data": async_redact_data(dict(entry.data), TO_REDACT),
        "devices": [
            {
                "index": index,
                "model": device.model,
                "series": device.series,
                "color": device.color,
                "device_type": device.device_type,
                "supported_commands": sorted(device.supported_commands),
                "state": dict(coordinator.data.get(device.device_id, {})),
            }
            for index, device in enumerate(coordinator.devices.values())
        ],
    }
