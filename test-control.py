from pathlib import Path
import os
import shutil
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page();p.set_content('<div></div>');p.add_script_tag(content=Path(__file__).with_name('europa-333-control.js').read_text());p.evaluate('''()=>{window.c=document.createElement('europa-333-control');document.body.append(c);window.cfg={target:'sensor.t',target_active:'sensor.a',temperature_display:'sensor.d',fan_speed:'sensor.f',cold_water_temperature:'sensor.c',show_history:false,enable_control:true,target_write:'number.t',write_limits:{target:{min:45,max:60}}};window.calls=0;window.st=(state,unit,extra={})=>({state:String(state),attributes:{unit_of_measurement:unit,...extra}});window.h={states:{'sensor.t':st(53,'°C'),'sensor.a':st(53,'°C'),'sensor.d':st(51,'°C'),'sensor.f':st(850,'rpm'),'sensor.c':st(12,'°C'),'number.t':st(53,'°C',{min:40,max:65,step:1})},callService:async(d,s,v)=>{calls++;h.states['sensor.t']=st(v.value,'°C');c.hass={...h};}};c.setConfig(cfg);c.hass=h;}''');assert p.evaluate('''()=>!!c.shadowRoot.querySelector('.fan-rotor.spinning')&&c.shadowRoot.textContent.includes('12 °C')&&!c.shadowRoot.querySelector('[data-section=water]').textContent.includes('Aktiver Warmwassersollwert')''');
 def run(value,accept):
  p.locator('europa-333-control button[data-write=target]').click()
  p.locator('dialog input').fill(str(value))
  if accept and p.locator('dialog [data-confirm]').is_enabled():p.locator('dialog [data-confirm]').click()
  else:p.locator('dialog [data-cancel]').click()
  p.wait_for_timeout(650)
 run(55,False);assert p.evaluate('()=>calls')==0
 run(70,True);assert p.evaluate('()=>calls')==0
 run(55,True);assert p.evaluate('()=>calls')==1;assert p.evaluate('()=>c.shadowRoot.textContent.includes("durch Leseentität bestätigt")')
 # No UI limits: use verified Number attributes; explicit limits narrow them.
 p.evaluate('()=>{const {write_limits,...rest}=cfg;c.setConfig(rest)}');assert p.evaluate('()=>c.writeInfo("target").min===40&&c.writeInfo("target").max===65')
 p.evaluate('()=>c.setConfig({...cfg,write_limits:{target:{min:52,max:55}}})');assert p.evaluate('()=>c.writeInfo("target").min===52&&c.writeInfo("target").max===55')
 # Verify stale read value invalidates confirmation.
 p.locator('europa-333-control button[data-write=target]').click();p.locator('dialog input').fill('54');p.evaluate('()=>{h={...h,states:{...h.states,"sensor.t":st(53,"°C")}};c.hass=h}');p.locator('dialog [data-confirm]').click();p.wait_for_timeout(100);assert p.evaluate('()=>calls')==1
 p.evaluate('()=>{c.setConfig({...cfg,enable_control:false});c.hass={...h,states:{...h.states,"sensor.f":st(0,"rpm")}}}');assert not p.locator('europa-333-control button[data-write=target]').count();assert not p.evaluate('()=>!!c.shadowRoot.querySelector(".fan-rotor.spinning")');print('Cold water, fan, duplicate target, write cancel, range, confirmed readback, disabled control: passed');b.close()
