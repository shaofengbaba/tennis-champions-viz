from playwright.sync_api import sync_playwright
import subprocess,time, pathlib, mimetypes,sys
from urllib.parse import urlsplit
root=str(pathlib.Path(__file__).resolve().parents[1])
server=subprocess.Popen(['python','-m','http.server','8765','--directory',root],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium' if pathlib.Path('/usr/bin/chromium').exists() else None,args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':1000}); errors=[]; page.on('pageerror',lambda e:errors.append(str(e))); page.on('console',lambda msg: print('CONSOLE',msg.text) if msg.type=='error' else None)
  page.set_default_timeout(9000)
  if '--embedded' in sys.argv:
   page.route('https://upload.wikimedia.org/**',lambda route:route.abort())
   page.route('https://thumb.wikimedia.org/**',lambda route:route.abort())
   import re,json
   base=pathlib.Path(root)
   page.set_content(re.sub(r'<script[^>]*>.*?</script>','', (base/'index.html').read_text(),flags=re.S).replace('<link rel="stylesheet" href="styles.css">','<style>'+ (base/'styles.css').read_text()+'</style>'))
   page.add_script_tag(content=(base/'lib/d3.v3.min.js').read_text())
   csvs={f'data/{f.name}':f.read_text() for f in (base/'data').glob('*.csv')}
   page.evaluate("(csvs)=>{const parse=d3.csv.parse; d3.csv=(url,row,callback)=>{try{callback(null,parse(csvs[url],row))}catch(e){callback(e)}};}",csvs)
   modules=['state','data','chart-utils','matrix','career','surface','network','story','main']
   js='\n'.join(re.sub(r'^import .*?;\n','', (base/f'js/{m}.js').read_text(),flags=re.M).replace('export ','') for m in modules)
   page.add_script_tag(content=js)
  else:
   page.goto('http://localhost:8765')
  page.wait_for_function("document.body.dataset.ready==='true' || !document.querySelector('#error').hidden",timeout=20000); print('error',page.locator('#error').inner_text()); print('ready',page.locator('body').get_attribute('data-ready')); print('cells',page.locator('.cell').count()); print('edges',page.locator('.edge').count()); assert page.locator('body').get_attribute('data-ready')=='true'; page.screenshot(path=str(pathlib.Path(root).parent/'Tennis_Motion_Initial.png'),full_page=True)
  def state(): return page.evaluate('tennisAudit.getState()')
  def cell(player,yr):return page.locator(f'.cell[data-player="{player}"][data-time="{yr}"]')
  assert page.locator('.cell').count()==273
  assert page.locator('#stat-titles').inner_text()=='94'
  assert page.locator('#point-reveal').is_hidden();page.locator('[data-guess=Federer]').click();assert page.locator('#point-reveal').is_visible();assert 'Correct' in page.locator('#point-answer').inner_text();page.locator('[data-guess=Djokovic]').click();assert 'Surprisingly' in page.locator('#point-answer').inner_text();assert page.locator('.photo-fallback').is_visible();assert page.locator('.story-prompt').count()==1
  assert cell(104745,2008).get_attribute('data-value')=='2'
  cell(104745,2008).locator('rect').click(); assert state()['selected']==[104745] and state()['yearFrom']==2008 and state()['yearTo']==2008
  assert page.locator('.career-full').get_attribute('data-last')=='22'
  assert page.locator('.surface-bar[data-player="104745"][data-surface="Clay"]').get_attribute('data-numerator')=='1'
  assert page.locator('.surface-bar[data-player="104745"][data-surface="Clay"]').get_attribute('data-denominator')=='1'
  page.locator('#reset').click(); page.locator('#scope').select_option('all'); assert sum(map(int,page.locator('.edge').evaluate_all('(els)=>els.map(e=>e.dataset.count)')))==229
  page.locator('#tournament').select_option('Wimbledon'); assert state()['scope']=='slam'; assert cell(104745,2008).get_attribute('data-value')=='1'; assert page.locator('.career-full[data-player="104745"]').get_attribute('data-last')=='2'
  page.locator('#reset').click();page.locator('#metric').select_option('ace');assert cell(101736,1986).get_attribute('data-state')=='missing';assert cell(207989,1986).get_attribute('data-state')=='no_record'
  page.locator('#reset').click();page.locator('[data-story="next"]').click();assert state()['timeMode']=='age';assert len(state()['selected'])==5
  assert page.locator('.career-full[data-player="207989"]').get_attribute('data-last')=='4'
  page.locator('#reset').click();page.locator('.node[data-player="104745"] circle').click();assert state()['selected']==[104745];assert page.locator('.career-full').count()==1
  page.locator('#reset').click();page.locator('#year-from').select_option('2024');page.locator('#year-to').select_option('2024');page.locator('#surface').select_option('Carpet');assert page.locator('.edge').count()==0
  page.locator('#reset').click(); assert page.locator('.cell').count()==273
  # Brush by dragging the west handle; default brush spans the whole period.
  handle=page.locator('.brush .resize.w rect'); handle.scroll_into_view_if_needed(); box=handle.bounding_box(); page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2); page.mouse.down(); page.mouse.move(box['x']+box['width']/2+200,box['y']+box['height']/2,steps=10); page.mouse.up();page.wait_for_function('tennisAudit.getState().yearFrom > 1986');assert state()['yearTo']==2024
  page.locator('#reset').click(); page.locator('.edge[data-a="103819"][data-b="104745"]').focus();page.keyboard.press('Enter');assert set(state()['selected'])=={103819,104745};assert page.locator('.career-full').count()==2
  page.locator('#reset').click(); assert page.locator('.cell').count()==273; assert not errors,errors
  page.locator('[data-court="Wimbledon"]').click();assert state()['tournament']=='Wimbledon' and state()['scope']=='slam';assert cell(104745,2008).get_attribute('data-value')=='1';assert page.locator('[data-court="Wimbledon"]').get_attribute('aria-pressed')=='true'
  page.locator('[data-court="Wimbledon"]').click();assert state()['tournament']=='all'
  page.locator('#featured-match').click();assert set(state()['selected'])=={104925,103819} and state()['yearFrom']==state()['yearTo']==2019 and state()['tournament']=='Wimbledon' and state()['surface']=='Grass';assert page.locator('.edge').count()==2;assert page.locator('.career-full').count()==2
  page.locator('#reset').click();assert not errors,errors
  assert page.locator('[data-portrait]').count()==7 and page.locator('[data-venue]').count()==4
  page.locator('[data-portrait="104745"]').click();assert state()['selected']==[104745];assert page.locator('[data-portrait="104745"]').get_attribute('aria-pressed')=='true'
  page.locator('[data-venue="Roland Garros"]').click();assert state()['tournament']=='Roland Garros' and state()['scope']=='slam';assert page.locator('[data-venue="Roland Garros"]').get_attribute('aria-pressed')=='true'
  page.locator('#reset').click();page.locator('#replay-play').click();assert state()['yearFrom']==state()['yearTo']==1986;page.wait_for_function('tennisAudit.getState().yearFrom>=1987',timeout=5000);page.locator('#replay-stop').click();paused=state()['yearFrom'];page.wait_for_timeout(1150);assert state()['yearFrom']==paused
  page.locator('#replay-play').click();page.locator('#reset').click();page.wait_for_timeout(1150);assert state()['yearFrom']==1986 and state()['yearTo']==2024
  page.locator('#motion-toggle').click();assert page.locator('body').evaluate("e=>e.classList.contains('motion-off')");assert page.locator('#motion-toggle').get_attribute('aria-pressed')=='false';page.locator('#motion-toggle').click()
  assert not errors,errors
  page.locator('#reset').click();page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(800);page.screenshot(path=str(pathlib.Path(root).parent/'Tennis_Motion_Desktop.png'),full_page=True)
  print('BROWSER TESTS PASS',errors);page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(pathlib.Path(root).parent/'Tennis_Motion_Mobile.png'),full_page=True);print('mobile width',page.evaluate('({body:document.body.scrollWidth,viewport:innerWidth})'));b.close()
finally:server.terminate();server.wait()
