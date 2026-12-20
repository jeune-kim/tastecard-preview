from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in [390,820,1280]:
  page=b.new_page(viewport={'width':width,'height':900},has_touch=width<1000);page.set_default_timeout(5000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((Path(__file__).parents[2]/'preview.html').read_text());r=page.locator('#root')
  def nav(s):page.get_by_role('button',name=s,exact=True).first.click()
  nav('내 모임');nav('새 모임 생성');r.locator('input').fill('QA 모임');nav('모임 생성');expect(r.get_by_role('heading',name='QA 모임')).to_be_visible();expect(page.locator('#status')).to_have_text('모임이 생성되었습니다.');code=r.get_by_text('가상 모임 코드:',exact=False).inner_text().split(': ')[1];page.select_option('#actor','b');nav('내 모임');nav('초대 코드로 참여');r.locator('input').fill(code);nav('참여하기');expect(r.get_by_text('2명 참여',exact=True)).to_be_visible();expect(page.locator('#status')).to_have_text('모임에 참여했습니다.');nav('네트워크');nav('명함첩');expect(r.get_by_role('heading',name='명함첩')).to_be_visible();nav('검색');r.locator('input').fill('김지현');r.locator('input').press('Enter');expect(r.get_by_role('heading',name='김지현')).to_be_visible();r.locator('input').fill('demo_a');r.get_by_role('button',name='검색',exact=True).click();expect(r.get_by_role('heading',name='김지현')).to_be_visible();nav('팔로워');expect(r.get_by_role('heading',name='팔로워')).to_be_visible();nav('요청');nav('보낸 요청');nav('내 카드');nav('개인정보 설정');nav('차단 목록');assert not errors,errors;print(f'PASS {width}px create/join feedback, directory, search Enter/button, navigation',flush=True);page.close()
 b.close()
