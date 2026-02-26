const puppeteer = require('puppeteer');
(async () => {
    const browser = await puppeteer.launch();
    const page = await browser.newPage();

    page.on('console', msg => console.log('PAGE LOG:', msg.text()));
    page.on('pageerror', error => console.log('PAGE ERROR:', error.message));
    page.on('requestfailed', request => console.log('REQUEST FAILED:', request.url(), request.failure()?.errorText));

    try {
        await page.goto('http://localhost:5173/');
        await new Promise(r => setTimeout(r, 2000));

        // Switch to register mode
        await page.evaluate(() => {
            const btns = Array.from(document.querySelectorAll('button'));
            const regBtn = btns.find(b => b.textContent && b.textContent.includes('Register'));
            if (regBtn) regBtn.click();
        });

        await new Promise(r => setTimeout(r, 1000));

        // Type name, email, password
        await page.type('input[name="name"]', 'Test Admin');
        const email = `admin${Date.now()}@example.com`;
        await page.type('input[name="email"]', email);
        await page.type('input[name="password"]', 'password123');

        // Click submit
        await page.evaluate(() => {
            const btns = Array.from(document.querySelectorAll('button[type="submit"]'));
            if (btns[0]) btns[0].click();
        });

        await new Promise(r => setTimeout(r, 5000));
    } catch (err) {
        console.error("GOTO ERROR:", err);
    }

    await browser.close();
})();
