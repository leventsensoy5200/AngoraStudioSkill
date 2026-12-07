"""Optional browser smoke check. Requires existing Python Playwright and Chromium.
Set CHROMIUM_EXECUTABLE to a local executable if bundled Chromium is unavailable.
No package installation, external resources or upload is performed.
"""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

html = (Path(__file__).resolve().parents[1] / 'examples/index.html').read_text(encoding='utf-8')
checks = []


def check(label, value):
    checks.append({'check':label, 'status':'PASS' if value else 'FAIL'})


with sync_playwright() as p:
    options = {'args':['--no-sandbox']} if os.environ.get('CI_NO_SANDBOX') == '1' else {}
    if os.environ.get('CHROMIUM_EXECUTABLE'):
        options['executable_path'] = os.environ['CHROMIUM_EXECUTABLE']
    browser = p.chromium.launch(**options)
    for width,height in [(1440,900),(390,844)]:
        for motion in ('no-preference','reduce'):
            context = browser.new_context(viewport={'width':width,'height':height}, reduced_motion=motion, offline=True)
            page = context.new_page()
            errors, requests = [], []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.on('request', lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
            page.set_content(html)
            label = f'{width}/{motion}'
            check(label+' content', page.get_by_role('heading',name='Form follows intent.').is_visible())
            check(label+' no overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
            summary = page.locator('summary').nth(1)
            summary.focus(); page.keyboard.press('Enter')
            check(label+' keyboard disclosure',page.locator('details').nth(1).evaluate('(e) => e.open'))
            if motion=='no-preference':
                page.locator('#replay').click()
                check(label+' actual animation',page.locator('#graphic').evaluate('(e)=>e.getAnimations().some(a=>a.playState==="running")'))
                page.wait_for_timeout(650)
                check(label+' visible end',page.locator('#graphic').evaluate('(e)=>getComputedStyle(e).opacity==="1" && getComputedStyle(e).clipPath==="none"'))
                page.locator('#replay').click();page.emulate_media(reduced_motion='reduce')
                page.wait_for_timeout(100)
                check(label+' live preference',not page.locator('#replay').is_visible() and page.locator('#graphic').evaluate('(e)=>e.getAnimations().length===0'))
            else:
                check(label+' reduced motion',not page.locator('#replay').is_visible() and page.locator('#graphic').evaluate('(e)=>e.getAnimations().length===0'))
            check(label+' no errors/network',not errors and not requests)
            context.close()
    context=browser.new_context(java_script_enabled=False,offline=True,viewport={'width':390,'height':844})
    page=context.new_page();page.set_content(html)
    check('No JS content',page.locator('#graphic').is_visible())
    page.locator('summary').nth(1).click()
    check('No JS disclosure',page.locator('details').nth(1).get_attribute('open') is not None)
    context.close();browser.close()
report={'scope':'Local Chromium HTML-content load, offline, 1440/390, normal/reduced, keyboard and no-JS fallback. File URL launch BLOCKED by environment policy. Not full WCAG or device acceptance.', 'checks':checks,'passed':sum(c['status']=='PASS' for c in checks),'failed':sum(c['status']=='FAIL' for c in checks)}
print(json.dumps(report,indent=2))
raise SystemExit(1 if report['failed'] else 0)
