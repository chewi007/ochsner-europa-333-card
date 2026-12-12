from pathlib import Path
import shutil, os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox'])
    page=browser.new_page(); errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content('<style>ha-card{display:block;width:700px}</style>')
    page.add_script_tag(content=Path(__file__).with_name('europa-333-control.js').read_text())
    page.evaluate('''()=>{const c=document.createElement('europa-333-control');document.body.append(c);window.c=c;c.setConfig({energy_total:'sensor.e',show_history:false,sections:[{id:'consumption'}]});c._hass={config:{time_zone:'Europe/Berlin'},states:{'sensor.e':{state:'178',attributes:{unit_of_measurement:'kWh'}}}};c.stats={week:[{t:Date.UTC(2026,11,7),v:1.5},{t:Date.UTC(2026,11,8),v:0},{t:Date.UTC(2026,11,9),v:-.2}],year:[{t:Date.UTC(2026,0,1),v:543.5}]};c.render()}''')
    card=page.locator('europa-333-control'); bars=card.locator('[data-energy-bin]'); assert bars.count()==3
    bars.nth(0).click(); assert '1,5 kWh' in card.locator('[aria-live=polite]').inner_text(); assert bars.nth(0).get_attribute('aria-pressed')=='true'
    bars.nth(2).focus(); page.keyboard.press('Enter'); assert '-0,2 kWh' in card.locator('[aria-live=polite]').inner_text()
    assert '07.12' in card.locator('svg').text_content(); card.locator('[data-energy-period=year]').click();assert bars.count()==1;assert 'Balken auswählen' in card.locator('[aria-live=polite]').inner_text();assert '543,5 kWh' in card.locator('.metrics').inner_text();assert not errors,errors
    print('Energy chart mouse, keyboard, date labels, zero/negative bins, period switch: passed')
    browser.close()
