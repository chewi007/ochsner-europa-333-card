# Europa 333 Control

Independent Home Assistant dashboard card for the OCHSNER Europa 333 domestic hot water heat pump. **v0.8.0 — pre-release.** Not affiliated with OCHSNER or Home Assistant.

Read-only by default. Optional control requires a verified Home Assistant Number entity. The card does not install Modbus or create entities.

## Features

- Modular responsive dashboard, tank temperatures, fan animation, optional external sensors and SG-Ready.
- Temperature and power history, Recorder energy statistics, observed runtime and starts.
- German/English interface, configurable entity mappings and advisory configuration checks.
- Explicit confirmation and readback for optional setpoint changes.

## Screenshots

Real Home Assistant dashboard with German labels. The readings are examples from a live installation.

### Dashboard overview

![Heat pump overview, hot water setpoint and electrical energy](docs/images/dashboard-overview.webp)

### Energy and operating analytics

![Temperature history, energy consumption and observed runtime](docs/images/energy-analytics.webp)

### Power history

![24-hour electrical power history](docs/images/power-history.webp)

## Install

### Manual
Copy `europa-333-control.js` into `/config/www/`. Register `/local/europa-333-control.js?v=0.8.0` as a JavaScript module under dashboard resources. Add a manual card using the configuration below. Reload the browser after updating.

### HACS custom repository (after publication)
Add the repository URL under HACS → Custom repositories, category Dashboard. Download the card and check that `/hacsfiles/europa-333-control/europa-333-control.js` is registered as a module. Remove any older manual resource for the same card before reloading. HACS installation has not yet been tested against a published repository.

```yaml
type: custom:europa-333-control
title: OCHSNER Europa 333
```

Open the card editor and map actual entities. See [example.yaml](example.yaml), [German setup guide](docs/setup-de.md) and [Modbus example](modbus-example.yaml). Merge the latter into your existing configuration only after checking the serial path, firmware, register types and scaling. It is not a universal register specification.

## Energy and history
Recorder must retain the relevant history. Cumulative energy statistics require a suitable sensor with long-term statistics, normally `total` or `total_increasing`. Power: W/kW; energy: Wh/kWh/MWh. Runtime is derived from the configured binary sensor, not necessarily compressor runtime. Costs are theoretical and do not account for PV/grid split. Missing or delayed statistics may yield partial results.

## Safety
Writing is disabled by default. Number entity limits must be validated for the specific appliance; optional UI limits only narrow them. The card confirmation is not a backend security boundary. A service call without error is not proof of hardware acceptance. Readback timeout does not mean rejection. Do not retry blindly. See [SECURITY.md](SECURITY.md).

## Development
See [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md), [review notes](docs/review-v0.8.0.md) and [release checklist](docs/release-checklist.md). MIT license.
