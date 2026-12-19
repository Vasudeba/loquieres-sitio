from playwright.sync_api import sync_playwright
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); 
    for w,h,tag in [(1280,900,'d'),(390,844,'m')]:
        c=b.new_context(viewport={'width':w,'height':h}); pg=c.new_page()
        pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.on('pageerror',lambda e: errs.append(str(e)))
        for u in ['index.html','buen-fin-2026.html','vs-ninja-af101-vs-cosori-pro-le-5qt.html','producto-ninja-af101.html']:
            pg.goto('http://localhost:8765/'+u); pg.wait_for_timeout(400)
            if u.startswith('producto'):
                pg.click('button.fav'); pg.wait_for_timeout(200)
            pg.screenshot(path=f'/tmp/claude-0/s_{tag}_{u[:12]}.png',full_page=(tag=='d' and u!='index.html'))
        pg.goto('http://localhost:8765/guardados.html'); pg.wait_for_timeout(300)
        print(tag,'guardados cards',pg.locator('#guardados-lista .card').count(), 'count', pg.locator('[data-fav-count]').first.inner_text())
        pg.goto('http://localhost:8765/index.html?q=perfume'); pg.wait_for_timeout(300)
        print('busqueda',pg.locator('#resultados li').count(), 'vistos', pg.locator('#vistos .card').count())
        pg.screenshot(path=f'/tmp/claude-0/s_{tag}_index2.png',full_page=True)
    b.close()
print('errores',errs)
