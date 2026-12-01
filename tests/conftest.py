"""Atomberg tests configuration."""

from collections.abc import Generator
import json
from pathlib import Path
from typing import Any
from unittest.mock import AsyncMock, MagicMock, patch

from ha_atomberg_integration import AtombergDevice
import pytest
from pytest_homeassistant.common import MockConfigEntry

from custom_components.atomberg.const import CONF_REFRESH_TOKEN, DOMAIN
from homeassistant.const import CONF_API_KEY

API_KEY = "test-api-key"
REFRESH_TOKEN = "test-refresh-token"

FIXTURES = Path(__file__).parent / "fixtures"


def load_fixture_array(filename: str) -> list[dict[str, Any]]:
    """Load a JSON array fixture from this repository."""
    return json.loads((FIXTURES / filename).read_text(encoding="utf-8"))


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations: None) -> None:
    """Load the integration from custom_components in every test."""


@pytest.fixture
def mock_setup_entry() -> Generator[AsyncMock]:
    """Override async_setup_entry."""
    with patch(
        "custom_components.atomberg.async_setup_entry", return_value=True
    ) as mock_setup_entry:
        yield mock_setup_entry


@pytest.fixture
def mock_config_entry() -> MockConfigEntry:
    """Return a config entry."""
    return MockConfigEntry(
        domain=DOMAIN,
        title="Atomberg",
        data={CONF_API_KEY: API_KEY, CONF_REFRESH_TOKEN: REFRESH_TOKEN},
        unique_id=API_KEY,
    )


@pytest.fixture
def mock_client_class() -> Generator[MagicMock]:
    """Mock the client class."""
    with (
        patch("custom_components.atomberg.AtombergClient", autospec=True) as mock_class,
        patch(
            "custom_components.atomberg.config_flow.AtombergClient",
            new=mock_class,
        ),
    ):
        yield mock_class


@pytest.fixture
def mock_client(mock_client_class: MagicMock) -> AsyncMock:
    """Mock a client returning two fans, a purifier and a lock."""
    client = mock_client_class.return_value
    client.async_get_devices.return_value = [
        AtombergDevice.from_api(device) for device in load_fixture_array("devices.json")
    ]
    client.async_get_states.return_value = {
        state["device_id"]: state for state in load_fixture_array("states.json")
    }
    client.async_get_guest_pin.return_value = {
        "otp": "482915",
        "validStartTime": 1793700000,
        "validEndTime": 1793714400,
    }
    return client
