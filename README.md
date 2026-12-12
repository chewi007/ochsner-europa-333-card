# Europa 333 Control

**Your OCHSNER Europa 333. At a glance. In Home Assistant.**

[![Release](https://img.shields.io/github/v/release/chewi007/ochsner-europa-333-card?include_prereleases)](https://github.com/chewi007/ochsner-europa-333-card/releases) [![License](https://img.shields.io/github/license/chewi007/ochsner-europa-333-card)](LICENSE) [![HACS](https://img.shields.io/badge/HACS-Custom%20repository-orange)](https://github.com/chewi007/ochsner-europa-333-card) [![Tests](https://github.com/chewi007/ochsner-europa-333-card/actions/workflows/tests.yml/badge.svg)](https://github.com/chewi007/ochsner-europa-333-card/actions/workflows/tests.yml)

A responsive, independent dashboard card for domestic hot water heat pumps. Monitor temperatures, understand energy consumption and optionally adjust verified setpoints — without leaving Home Assistant.

[Installation](#installation) · [Configuration](#configuration) · [Energy analytics](#energy-analytics) · [Safety](#optional-control-and-safety) · [Deutsch](docs/setup-de.md)

![Europa 333 live dashboard with tank temperatures, fan, SG-Ready and hot water target](docs/images/dashboard-overview.webp)

## What you get

| Monitor | Understand | Control (optional) |
| --- | --- | --- |
| Tank temperatures and animated fan | Temperature and power history | Setpoint editing |
| SG-Ready and observed operating state | Daily, weekly, monthly and yearly energy | Explicit confirmation and readback |
| Optional external water and air sensors | Runtime, starts and theoretical costs | Limits from verified Number entities |

Arrange modules, hide unused sections and choose full or half width. Click live measurements to open native Home Assistant entity details. German and English interface included.

## Energy analytics

![Temperature history, energy consumption and operating analysis](docs/images/energy-analytics.webp)
![Electrical power history during a heating cycle](docs/images/power-history.webp)

Screenshots show a real installation on an earlier release; v0.9.0 adds date labels and selectable energy bars. Select a bar by mouse, touch or keyboard to see its date and consumption. No additional polling is required.

## Installation

### HACS — custom repository

1. Open HACS → menu → Custom repositories.
2. Add `https://github.com/chewi007/ochsner-europa-333-card` as **Dashboard**.
3. Search for **Europa 333 Control**, download and reload your browser. Enable pre-releases if necessary.
4. Check dashboard resources for `/hacsfiles/ochsner-europa-333-card/europa-333-control.js` (HACS may append a query parameter). Remove duplicate manual resources.
5. Add the card via the dashboard editor.

[![Open repository in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=chewi007&repository=ochsner-europa-333-card&category=plugin)

Custom-repository installation has been confirmed by the project owner with v0.8.0. Default HACS catalog inclusion is pending; v0.9.0 upgrade requires a real installation test.

### Manual installation

Download `europa-333-control.js` from [Releases](https://github.com/chewi007/ochsner-europa-333-card/releases), copy it to `/config/www/`, and register `/local/europa-333-control.js?v=0.9.0` as a JavaScript module in Dashboard resources. Do not register both HACS and manual copies.

## Configuration

This card uses existing Home Assistant entities. It does **not** create a Modbus integration or sensors. No specific energy meter, PV vendor or entity name is required.

```yaml
type: custom:europa-333-control
title: OCHSNER Europa 333
temperature_top: sensor.your_tank_top
temperature_middle: sensor.your_tank_middle
target: sensor.your_target
power: sensor.your_power
energy_total: sensor.your_cumulative_energy
enable_control: false
```

Replace placeholders or select entities in the visual editor. Optional sensors can be omitted. See [full card example](example.yaml), [German setup guide](docs/setup-de.md) and [Modbus example](modbus-example.yaml). Verify hardware, firmware, register types and scaling before using the Modbus example.

### How energy values work

Consumption uses Recorder interval `change` statistics in kWh, not the current meter reading. A reset of a properly configured cumulative meter may explain why yearly usage exceeds the live total. Missing statistics or erroneous historical spikes require checking Developer Tools → Statistics. The card does not invent missing data or silently clamp signed corrections. Energy sensors must support long-term statistics; power uses W/kW and energy Wh/kWh/MWh. Runtime and starts reflect the chosen binary sensor, not necessarily compressor activity. Cost estimates exclude the PV/grid split.

## Optional control and safety

Read-only by default. To enable writes, configure a verified Number entity with appliance-specific limits and a readback sensor. The visual confirmation does not protect direct backend service calls. A successful service call alone does not prove hardware acceptance; a timeout is not proof of rejection. Do not retry blindly. See [security policy](SECURITY.md).

## Support & development

- [Report an issue](https://github.com/chewi007/ochsner-europa-333-card/issues) — include version, HA version and sanitized configuration.
- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Release checklist](docs/release-checklist.md)
- Independent community project, not affiliated with OCHSNER, Home Assistant or HACS. MIT licensed.
