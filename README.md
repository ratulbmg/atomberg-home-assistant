<p align="center"><img src="https://raw.githubusercontent.com/ratulbmg/atomberg-home-assistant/main/docs/logo.png" width="128" alt="Atomberg for Home Assistant logo"></p>

# Atomberg for Home Assistant

Control your Atomberg smart fans, water purifiers and smart locks from Home Assistant,
through the official [Atomberg public cloud API](https://developer.atomberg-iot.com/).

[![Validate](https://github.com/ratulbmg/atomberg-home-assistant/actions/workflows/validate.yml/badge.svg)](https://github.com/ratulbmg/atomberg-home-assistant/actions/workflows/validate.yml)

## Supported devices

The integration supports every device that your Atomberg account exposes through the
public API:

- **Smart fans** with Wi-Fi, including Renesa, Renesa+, Renesa Fusion, Renesa Elite,
  Studio+, Studio Nexus, Aris, Aris Gladius, Aris Contour, Aris Starlight, Erica and
  Emperion Magna
- **Water purifiers**
- **Smart locks**

Fans that are only reachable through an IR blaster or a remote control are not supported,
because the public API cannot reach them.

## Entities

### Fans

| Entity | Description |
| --- | --- |
| Fan | On/off and 6 speeds |
| LED light | On/off, brightness and the daylight, cool and warm light modes, where the fan supports them |
| Timer | Off, 1, 2, 3 or 6 hours |
| Sleep mode | The fan's own sleep mode |

### Water purifiers

| Entity | Description |
| --- | --- |
| Purification mode | RO only, Adaptive, the TasteTune modes and Vacation |
| Fallback mode | The mode used when adaptive purification is not possible |
| TDS threshold | Input TDS level that decides between RO and UF treatment |
| Idle display sleep | Turns the display off while the purifier is idle |
| Sleep window | A daily window, with its start and end time |
| Input TDS, Tank TDS, Last reported | Sensors |
| Filter choked, Valve fault, System fault, No water, Tank full | Problem and status sensors |

### Smart locks

| Entity | Description |
| --- | --- |
| Generate guest PIN | Creates a guest PIN and shows it in a notification |
| Battery, Unlock count, Firmware version | Sensors |

## Installation

### Through the Home Assistant Marketplace

[![Open your Home Assistant instance and add this repository to the Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ratulbmg&repository=atomberg-home-assistant&category=integration)

1. Add this repository to the Marketplace with the button above, or through
   **Settings** > **Marketplace** > the three-dot menu > **Custom repositories**.
2. Search for **Atomberg** and select **Download**.
3. Restart Home Assistant if you are asked to, then add the integration with the
   button below.

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start?domain=atomberg)

### Manually

Copy `custom_components/atomberg` into the `custom_components` folder of your Home
Assistant configuration, then restart Home Assistant.

## Configuration

You need an API key and a refresh token from your Atomberg account.

1. Install the **Atomberg Home** app and add your devices to it.
2. In the app, enable developer mode.
3. Generate your API key and refresh token. See the
   [Atomberg developer portal](https://developer.atomberg-iot.com/) for the current steps.
4. Enter both in Home Assistant when you add the integration.

Keep your API key and refresh token private. Anyone who has them can control your devices.

## How it updates

The integration polls the Atomberg cloud every 30 minutes, and one request returns the
state of every device on your account.

When you change something in Home Assistant, the new value is shown right away without
another request.

Atomberg limits the public API to 100 requests per day for your account. The Atomberg
Home app and any other tool using the same account count toward that limit. Because of
this, changes you make outside Home Assistant can take up to 30 minutes to appear.

## Known limitations

- The integration needs an internet connection. The Atomberg public API offers no local
  control.
- State changes made outside Home Assistant can take up to 30 minutes to appear.
- Fans controlled through an IR blaster or a remote are not supported.

## Troubleshooting

**"Invalid authentication" when setting up:** the API key or refresh token isn't valid.
Generate a new pair in the Atomberg Home app and enter them again, copying carefully.

**Home Assistant asks you to re-authenticate:** Atomberg rejected your credentials, which
happens when the refresh token is replaced or expires. Generate a new API key and refresh
token, then follow the prompt. Use credentials from the same Atomberg account.

**Values are slow to update, or commands fail:** you may have reached the limit of 100
requests per day. Wait until it resets, and avoid other tools that use the same API key.

## Contributing

Issues and pull requests are welcome in this repository. The API client lives in a
separate library, [ha-atomberg-integration](https://github.com/ratulbmg/ha-atomberg-integration).

## License

This project is published under the MIT license. See [LICENSE](LICENSE).

Atomberg is a trademark of its respective owner. This integration is not affiliated with
or endorsed by Atomberg.
