const fs = require('fs');

// Replace all text-ink-900 (a custom class that's likely just text-slate-900 with no dark variant)
// with text-slate-800 dark:text-slate-100 across all pages
const files = [
    'src/pages/EmployeeDashboard.jsx',
    'src/pages/ManagerDashboard.jsx',
    'src/pages/AdminPanel.jsx',
];

files.forEach(f => {
    if (!fs.existsSync(f)) return;
    let content = fs.readFileSync(f, 'utf8');

    // Fix text-ink-900 -> proper dark variant
    content = content.replace(/text-ink-900/g, 'text-slate-800 dark:text-slate-100');

    // Fix any remaining text-slate-900 without dark variant in JSX
    content = content.replace(/text-slate-900(?! dark:)/g, 'text-slate-900 dark:text-white');

    // Fix text-brand-700 (likely dark invisible)
    content = content.replace(/text-brand-700(?! dark:)/g, 'text-indigo-600 dark:text-indigo-300');

    fs.writeFileSync(f, content);
    console.log(`Fixed ${f}`);
});
