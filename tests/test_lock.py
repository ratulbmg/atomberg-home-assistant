"""Tests for Atomberg smart lock entities."""

import pytest
from pytest_homeassistant.common import MockConfigEntry

from homeassistant.core import HomeAssistant

from . import setup_integration


@pytest.mark.parametrize(
    ("entity_id", "expected"),
    [
        ("sensor.front_door_battery", "80"),
        ("sensor.front_door_unlock_count", "42"),
        ("sensor.front_door_firmware_version", "1.2.3"),
    ],
)
@pytest.mark.usefixtures("mock_client")
async def test_states(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_id: str,
    expected: str,
) -> None:
    """Test lock sensors read from the device state."""
    await setup_integration(hass, mock_config_entry)

    assert hass.states.get(entity_id).state == expected


@pytest.mark.usefixtures("mock_client")
async def test_no_lock_entity_is_created(
    hass: HomeAssistant, mock_config_entry: MockConfigEntry
) -> None:
    """Test no lock or unlock control is offered, as the API does not allow it."""
    await setup_integration(hass, mock_config_entry)

    assert hass.states.async_entity_ids("lock") == []


@pytest.mark.usefixtures("mock_client")
async def test_no_guest_pin_entity_is_created(
    hass: HomeAssistant, mock_config_entry: MockConfigEntry
) -> None:
    """Test no access code can be generated through a regular entity."""
    await setup_integration(hass, mock_config_entry)

    assert hass.states.async_entity_ids("button") == []
