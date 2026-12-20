from pathlib import Path
from playwright.sync_api import sync_playwright, expect
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});page.set_default_timeout(5000);page.set_content((Path(__file__).parents[2]/'preview.html').read_text());page.evaluate('window.confirm=()=>true');r=page.locator('#root')
 def nav(s): page.get_by_role('button',name=s,exact=True).first.click()
 def search(name):
  nav('네트워크');nav('검색');r.locator('input').fill(name);r.get_by_role('button',name='검색',exact=True).click()
 def follow(a,b,name):
  page.select_option('#actor',a);search(name);r.get_by_role('button',name='팔로우 요청',exact=True).click();r.get_by_role('button',name='팔로우 요청 보내기').click();expect(r.get_by_text('대기 중',exact=True)).to_be_visible();r.get_by_label('요청 상태').select_option('pending');expect(r.get_by_text('대기 중',exact=True)).to_be_visible();page.select_option('#actor',b);nav('네트워크');nav('요청');r.get_by_role('button',name='승인',exact=True).click();expect(r.get_by_text('승인됨',exact=True)).to_be_visible()
 follow('a','b','홍길동');follow('b','a','김지현')
 for a,name in [('a','홍길동'),('b','김지현')]:
  page.select_option('#actor',a);search(name);r.get_by_role('button',name='명함 보기').click();r.locator('summary').click();r.get_by_role('button',name='팔로우 종료',exact=True).click();page.get_by_role('dialog').get_by_role('button',name='확인').click();expect(r.get_by_text(name,exact=True).first).to_be_visible()
 # block from archive, then check both accounts and room
 page.select_option('#actor','a');nav('네트워크');nav('Archive');expect(r.get_by_text('홍길동',exact=True).first).to_be_visible();r.get_by_role('button',name='차단',exact=True).click();page.get_by_role('dialog').get_by_role('button',name='확인').click();expect(r.get_by_text('홍길동',exact=True)).to_have_count(0)
 page.select_option('#actor','b');nav('네트워크');nav('Archive');expect(r.get_by_text('김지현',exact=True)).to_have_count(0)
 for a,name in [('a','홍길동'),('b','김지현')]:
  page.select_option('#actor',a);nav('내 모임');r.get_by_role('button',name='모임 열기').click();expect(r.get_by_text('2명 참여',exact=True)).to_be_visible();expect(r.get_by_text(name+' · '+('내가 차단한 사용자' if a=='a' else '명함 열람 불가'),exact=True)).to_be_visible();expect(r.get_by_text(name,exact=True)).to_have_count(0)
 print('PASS mobile bilateral archive deletion, room count and card hiding, status filter');b.close()
