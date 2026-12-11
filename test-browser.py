"""Chromium regression test: actual DOM and mouse interactions; mock HA backend."""
from pathlib import Path
import os
import shutil
import sys
from playwright.sync_api import sync_playwright

script = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('europa-333-control.js')
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':820,'height':650})
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content('''<style>body{margin:0}#scroll{height:620px;overflow:auto;width:800px}ha-card{display:block}</style><div id="scroll"><div style="height:80px"></div></div>''')
    page.evaluate('''() => {window.mounts=0;customElements.define('ha-card',class extends HTMLElement{connectedCallback(){window.mounts++}})}''')
    page.add_script_tag(content=script.read_text())
    page.evaluate('''() => {
      const c=document.createElement('europa-333-control'); window.c=c;
      const cfg={temperature_top:'sensor.top',temperature_middle:'sensor.mid',target:'sensor.target',operation:'binary_sensor.run',sg_ready:'sensor.sg',power:'sensor.p',energy_total:'sensor.e',energy_price:.30};
      window.cfg=cfg;
      document.querySelector('#scroll').append(c); c.setConfig(cfg);
      window.state=(v,u)=>({state:String(v),attributes:{unit_of_measurement:u}});
      const now=Date.now(), iso=t=>new Date(t).toISOString(); window.calls=0;
      const values={'sensor.top':[[0,51.2],[1,52.4],[2,50.9]],'sensor.mid':[[0,50.2],[1,51.4],[2,49.9]],'binary_sensor.run':[[0,'off'],[1,'on'],[2,'off']],'sensor.p':[[0,3],[1,487],[2,3]]};
      window.h={config:{time_zone:'Europe/Berlin'},states:{'sensor.top':state(51.2,'°C'),'sensor.mid':state(52,'°C'),'sensor.target':state(53,'°C'),'binary_sensor.run':state('off'),'sensor.sg':state('normal'),'sensor.p':state(3,'W'),'sensor.e':state(200,'kWh')},callApi:async(method,url)=>{window.calls++;const u=new URL(url,'https://mock.local');const ids=u.searchParams.get('filter_entity_id').split(',');let start=Date.parse(decodeURIComponent(u.pathname.split('/').pop()));await new Promise(r=>setTimeout(r,500));return ids.map(id=>(values[id]||[]).map(([i,v])=>({entity_id:id,state:String(v),last_changed:iso(start+(now-start)*i/3)})));},callWS:async q=>{window.calls++;await new Promise(r=>setTimeout(r,550));return {'sensor.e':[{start:now-3600000,change:1.5}]}}};
      c.hass=h;
      window.original=c.shadowRoot.querySelector('ha-card');
      window.originalButton=c.shadowRoot.querySelector('[data-period="168"]');
      const scroll=document.querySelector('#scroll');scroll.scrollTop=500;window.scrollBefore=scroll.scrollTop;
      window.initialPlot=c.shadowRoot.querySelector('.plot-frame.temperature')?.getBoundingClientRect().height;
    }''')
    page.wait_for_timeout(800)
    results=page.evaluate('''()=>({mounts,cardRetained:original===c.shadowRoot.querySelector('ha-card'),buttonRetained:originalButton===c.shadowRoot.querySelector('[data-period="168"]'),history:c.history.length,stats:c.stats?.day?.[0]?.v,runtime:c.runtime?.known,scrollBefore,scrollAfter:document.querySelector('#scroll').scrollTop,initialPlot,finalPlot:c.shadowRoot.querySelector('.plot-frame.temperature')?.getBoundingClientRect().height})''')
    print('Delayed data:',results)
    assert results['cardRetained'] and results['buttonRetained'], results
    assert results['history']==4 and results['stats']==1.5 and results['runtime']>0, results
    assert abs(results['scrollBefore']-results['scrollAfter'])<=2, results
    assert abs(results['initialPlot']-results['finalPlot'])<=1, results
    page.locator('europa-333-control').locator('button[data-period="168"]').click()
    page.wait_for_timeout(700)
    assert page.evaluate('''()=>c.period===168&&c.history.length===4&&c.shadowRoot.querySelector('[data-period="168"]').classList.contains('selected')&&!!c.shadowRoot.querySelector('svg[aria-label="Temperaturverlauf"]')''')
    page.locator('europa-333-control').locator('button[data-energy-period="month"]').click()
    assert page.evaluate('''()=>c.energyPeriod==='month'&&c.shadowRoot.querySelector('[data-energy-period="month"]').classList.contains('selected')&&!!c.shadowRoot.querySelector('svg[aria-label="Energieverbrauch"]')''')
    results=page.evaluate('''()=>{const before=calls, oldHistory=c.history, oldCard=c.shadowRoot.querySelector('ha-card'),oldButton=c.shadowRoot.querySelector('[data-energy-period="month"]');c.setConfig(Object.fromEntries(Object.entries(cfg).reverse()));for(let i=0;i<30;i++)c.hass={...h,states:{...h.states,'sensor.top':state(51+i/100,'°C')}};return {cardRetained:oldCard===c.shadowRoot.querySelector('ha-card'),buttonRetained:oldButton===c.shadowRoot.querySelector('[data-energy-period="month"]'),historyRetained:oldHistory===c.history,extraRequests:calls-before,period:c.period,energyPeriod:c.energyPeriod,focusRetained:c.shadowRoot.activeElement===oldButton}}''')
    print('Repeated config and live updates:',results)
    assert results['cardRetained'] and results['buttonRetained'] and results['historyRetained'] and results['extraRequests']==0 and results['period']==168 and results['energyPeriod']=='month' and results['focusRetained'], results
    # Modular layout: explicit order, disabled and unconfigured sections.
    page.evaluate("""()=>{c.setConfig({...cfg,sections:[{id:'energy',wide:false},{id:'plant',enabled:false},{id:'sg'},{id:'water',wide:false},{id:'power_history',wide:true},{id:'diagnostics'},{id:'energy'}]});}""")
    page.wait_for_timeout(800)
    assert page.evaluate("""()=>Array.from(c.shadowRoot.querySelectorAll('[data-section]'),e=>e.dataset.section).join(',')==='energy,water,power_history'""")
    assert page.evaluate("""()=>c.shadowRoot.querySelector('[data-section=energy]').classList.contains('half')&&c.shadowRoot.querySelector('[data-section=power_history]').classList.contains('wide')""")
    page.locator('europa-333-control').locator('button[data-period="720"]').click()
    page.wait_for_timeout(750)
    assert page.evaluate("""()=>c.period===720&&!!c.shadowRoot.querySelector('svg[aria-label="Leistungsverlauf"]')""")
    page.evaluate("""()=>{const editor=document.createElement('europa-333-editor');document.body.append(editor);editor.setConfig(cfg);window.editor=editor;window.changed=null;editor.addEventListener('config-changed',e=>window.changed=e.detail.config);}""")
    page.locator('europa-333-editor [data-layout-editor] summary').first.click()
    page.locator('europa-333-editor [data-layout-editor]').first.locator('input[type=checkbox]').first.uncheck()
    assert page.evaluate("""()=>changed.sections.find(m=>m.id==='plant').enabled===false""")
    page.locator('europa-333-editor [data-layout-editor]').first.locator('button').nth(3).click()
    assert page.evaluate("""()=>changed.sections.find(m=>m.id==='water').wide===true""")
    page.locator('europa-333-editor [data-layout-editor]').first.locator('button').nth(4).click()
    assert page.evaluate("""()=>changed.sections[0].id==='water'""")
    print('Module visibility, ordering, width, standalone power controls, editor interactions: passed')
    print('Browser errors:',errors)
    assert not errors
    browser.close()
