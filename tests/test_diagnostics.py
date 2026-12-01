"""Tests for the Atomberg diagnostics."""

from unittest.mock import AsyncMock

import pytest
from pytest_homeassistant.common import MockConfigEntry
from pytest_homeassistant.components.diagnostics import get_diagnostics_for_config_entry
from pytest_homeassistant.typing import ClientSessionGenerator

from homeassistant.const import CONF_API_KEY
from homeassistant.core import HomeAssistant

from . import setup_integration
from .conftest import CONF_REFRESH_TOKEN

REDACTED = "**REDACTED**"


@pytest.mark.usefixtures("mock_client")
async def test_diagnostics(
    hass: HomeAssistant,
    hass_client: ClientSessionGenerator,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test diagnostics redact the credentials and list every device."""
    await setup_integration(hass, mock_config_entry)

    result = await get_diagnostics_for_config_entry(
        hass, hass_client, mock_config_entry
    )

    assert result["entry_data"][CONF_API_KEY] == REDACTED
    assert result["entry_data"][CONF_REFRESH_TOKEN] == REDACTED
    assert [device["device_type"] for device in result["devices"]] == [
        "fan",
        "fan",
        "water_purifier",
        "lock",
    ]
    assert result["devices"][0]["state"]["power"] is True
    assert all("device_id" not in device for device in result["devices"])


@pytest.mark.usefixtures("mock_client")
async def test_diagnostics_offline_device(
    hass: HomeAssistant,
    hass_client: ClientSessionGenerator,
    mock_config_entry: MockConfigEntry,
    mock_client: AsyncMock,
) -> None:
    """Test a device missing from the state response still appears."""
    states = mock_client.async_get_states.return_value
    mock_client.async_get_states.return_value = {
        device_id: state
        for device_id, state in states.items()
        if device_id != "a4cf12999999"
    }
    await setup_integration(hass, mock_config_entry)

    result = await get_diagnostics_for_config_entry(
        hass, hass_client, mock_config_entry
    )

    assert result["devices"][3]["state"] == {}
