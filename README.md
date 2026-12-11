# Europa 333 Control v0.7.0 — Community Ready (preview)

Update `/local/europa-333-control.js?v=0.7.0`. Existing YAML remains valid. The card is read-only unless explicitly enabled and a valid Number entity is configured. No new helpers or Modbus writes are created by this release.

## Setup
1. Add the custom card and open its editor. Language defaults to the Home Assistant locale (English or German; other languages fall back to German). Set `language: en` or `language: de` to override it.
2. Assign available temperature and operating sensors in the editor. There are no mandatory named entities. For meaningful data assign at least one measurement. Suggestions use known example entity IDs only and do not overwrite existing mappings; manually select other entities.
3. Optionally select power (W/kW), cumulative energy (Wh/kWh/MWh), SG-Ready and external temperatures. Expand advanced entities for other mappings. Choose layout sections.
4. Review the configuration check for missing/unavailable entities, unexpected units and incomplete write settings. These are advisory checks, not certification of hardware compatibility. Only enable writing with a verified Number entity and verified backend limits.

Most card/editor labels and the control dialog support German and English. Backend errors and entity states may remain in their original language. English and German are tested on representative views; full linguistic review is outstanding. The existing editor provides guided configuration and validation; this is not a separate step-by-step wizard or automatic hardware discovery.

## Tests
`node --check europa-333-control.js`, `node test.cjs`, `python test-browser.py`, `python test-control.py`, `python test-entity-links.py`, `python test-community.py` (Python Playwright + Chromium; mocked Home Assistant). Browser test selector updated to target layout controls rather than the first details element. Physical Modbus writes and live Home Assistant are not tested by these tests.

## Previous version

# Europa 333 Control v0.6.0 — Professional Control (Alpha)

Based on v0.4.5. Update resource to `/local/europa-333-control.js?v=0.6.0`. Existing configuration is retained. The control dialog now uses an HTML modal separate from the live card renderer. Confirm explicitly before sending `number.set_value`; changing the input alone never writes. Readback is checked for up to 10 seconds. A timeout does not mean the command was rejected. The configuration and starting value are rechecked before sending.

The editor shows the version and provides **Schreibgrenzen & Sicherheit**. Leave both limit fields empty and save to use the Number entity's min/max/step, or enter both to narrow its allowed range. Existing `write_limits` remain valid. Enabling control explicitly and selecting a verified Number entity is still required. Backend limits must themselves be verified for the particular device; UI confirmation cannot protect direct service calls. No additional helpers are created. `modbus-example.yaml` shows the core read configuration and a commented, provisional example for register 2200 only. Other write registers and full register coverage are not verified. Do not overwrite an existing working Modbus configuration with this example.

Language: new control dialog and write feedback support German/English based on the HA locale. The rest of the dashboard/editor is still German.

Tests: `node --check europa-333-control.js`, `node test.cjs`, `python test-browser.py`, `python test-control.py`, `python test-entity-links.py` (mock HA, Chromium). Actual HA and physical write readback remain to be verified.

## Previous release notes

# V0.4.5 – Entity details

Temperature and fan values in the SVG open native Home Assistant entity details. Keyboard: Enter/Space. Missing write prerequisites are now indicated in the warm-water section. No changes to history, rendering, or write validation.

# Europa 333 Control v0.4.4 (Alpha)
Independent Lovelace card, read-only by default for OCHSNER Europa 333. No OTS dependency.

## Install / update
Copy `europa-333-control.js` to HA `/config/www/`. Register/update module resource `/local/europa-333-control.js?v=0.4.4`. Reload browser. Existing `custom:europa-333-control` configurations remain compatible. See example.yaml.

## Energy and operation
Select a power sensor (W/kW) and cumulative energy sensor (Wh/kWh/MWh) in the editor. Recorder statistics must be enabled and available for the energy sensor (state_class total or total_increasing). Energy statistics use recorder/statistics_during_period, requesting change in kWh. Calendar periods use HA time zone; week starts Monday. Current interval may lag and missing history can produce partial totals; do not treat these as billing-grade. Optional energy_price (EUR/kWh) calculates theoretical cost, not actual PV/grid split. Existing daily/monthly/yearly entity mappings remain supported. If only power exists, use HA's Integral helper to create an energy sensor. No helper is automatically created.
Operation history derives today's observed runtime and off-to-on transitions from the configured threshold sensor; unknown/unavailable intervals are excluded. This does not identify compressor or heater separately. Power and temperature history depend on recorder retention. Graphs show heating bands from operation history. No synthetic historical values.

## Optional fields
Unassigned values and sections are hidden. Unavailable configured values remain marked. Basic editor plus expandable advanced entity fields. All previously supported 18 register mappings remain. SG-Ready enum locked/normal/released/start_up is displayed separately from actual operation. No automatic PV configuration or write commands.

## Test status
Run `node --check europa-333-control.js` and `node test.cjs`. Tests use simulated HA states and API responses, not a live Home Assistant instance. Alpha: verify actual recorder data and rendering in HA. Full manufacturer register coverage has not been verified.

## Stability reference build
Based on v0.4.0, the last version reported to work in a real HA installation. The stability baseline deliberately excluded v0.5.x changes. No changes to the underlying REST history requests, Recorder queries, entity mappings or the statistics algorithms. Prevents full shadow DOM replacement during live updates and reserves plot space before histories arrive. Identical configurations do not reset data. Includes a browser regression test for scroll position, card identity, delayed history, actual clicks, and repeated identical configuration updates. A real HA test is still required.

## Compact status update
Based on the user-confirmed v0.4.1 baseline. Operation and SG-Ready are adjacent pills below the device SVG, shown only when configured. The separate SG-Ready panel and duplicate header status are removed. History, recorder, rendering update algorithm and configuration remain unchanged. Writing controls remain disabled.

## Modular layout (v0.4.3)
Based on v0.4.2. The layout editor allows enabling, disabling, reordering and choosing full or half width for nine sections. SG-Ready and operation remain pills in the plant section. With no sections setting, all applicable modules are shown. An explicit sections list selects only the listed, enabled modules. Legacy unknown section IDs (including sg and control) are ignored. Unconfigured data modules remain hidden. Narrow cards stack modules in one column. Multiple instances can be placed independently on the dashboard. Power-only history has its own period controls if the temperature chart is absent. Existing history and Recorder requests remain unchanged, including background requests for configured entities even when their modules are hidden. No write controls yet. Run `python test-browser.py` with Playwright and Chromium for the mock backend regression and editor tests.

## Refined UI and safe control (v0.4.4)
Based on v0.4.3. Compact water panel, identical active target hidden, display temperature only on device, optional cold_water_temperature, existing air_in and air_out fields, copper/blue palette, animated fan driven by fan_speed or operation fallback if no speed entity configured. Animation respects reduced motion.

Writing is disabled by default. To enable, set enable_control: true, select a real number entity (not a helper without a verified hardware write path), configure the corresponding read sensor and explicitly set verified write_limits for that read key. Supported pairs: target/target_write, legionella_target/legionella_write, fan_target/fan_write, surplus_target/surplus_write. Units must match (°C, °C, %, W respectively). Limits must be numeric and intersect the number entity min/max; step is enforced. Browser-native input and confirmation dialogs precede number.set_value. Readback checks the configured read entity; no automatic Modbus writes or new helpers are created. Manufacturer limits and physical write paths are not verified; keep disabled until confirmed. The frontend confirmation is not a backend security boundary.

Run python test-control.py for mock browser control tests in addition to the previous regression suite.
