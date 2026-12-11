from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox'])
    p=browser.new_page(viewport={'width':1000,'height':900}); p.set_content('<style>ha-card{display:block}</style>'); p.add_script_tag(content=Path(__file__).with_name('europa-333-control.js').read_text())
    keys=['temperature_top','temperature_middle','temperature_display','evaporator','fan_speed','cold_water_temperature','air_in','air_out']
    p.evaluate('''keys=>{window.c=document.createElement('europa-333-control');document.body.append(c);window.events=[];document.addEventListener('hass-more-info',e=>events.push(e.detail.entityId));c.setConfig({...Object.fromEntries(keys.map(k=>[k,'sensor.'+k])),show_history:false});c.hass={states:Object.fromEntries(keys.map(k=>['sensor.'+k,{state:'51',attributes:{unit_of_measurement:k==='fan_speed'?'rpm':'°C'}}]))};}''',keys)
    for k in keys:
        loc=p.locator('europa-333-control').locator(f'svg [data-key="{k}"]'); loc.click(); assert p.evaluate('events.at(-1)')=='sensor.'+k; loc.focus(); loc.press('Enter'); assert p.evaluate('events.at(-1)')=='sensor.'+k
    assert p.evaluate('events.length')==16
    browser.close()
print('All 8 SVG values: mouse and keyboard entity events passed')
