const fs = require('fs');
const files = [
    'src/pages/ManagerDashboard.jsx',
    'src/pages/EmployeeDashboard.jsx',
    'src/pages/AdminPanel.jsx',
    'src/components/ReimbursementTable.jsx'
];

files.forEach(f => {
    if (fs.existsSync(f)) {
        let content = fs.readFileSync(f, 'utf8');
        // Remove empty toasts
        content = content.replace(/[ \t]*toast\.error\(""\);\r?\n?/g, '');
        content = content.replace(/[ \t]*toast\.success\(""\);\r?\n?/g, '');

        // Convert USD to INR
        content = content.replace(/currency:\s*"USD"/g, 'currency: "INR"');
        content = content.replace(/Intl\.NumberFormat\(undefined/g, 'Intl.NumberFormat("en-IN"');

        fs.writeFileSync(f, content);
        console.log(`Updated ${f}`);
    }
});
