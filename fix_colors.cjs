const fs = require('fs');

// Fix LeaveTable action buttons - tone down rose to slate
let lt = fs.readFileSync('src/components/LeaveTable.jsx', 'utf8');
lt = lt.replace(
    /className="rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 px-3 py-1\.5 text-xs font-bold text-rose-600 dark:text-rose-400 hover:bg-rose-50 dark:hover:bg-rose-500\/10 transition-colors shadow-sm disabled:opacity-50"/g,
    'className="rounded-lg border border-slate-200 dark:border-slate-700 bg-transparent px-3 py-1.5 text-xs font-semibold text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-700/50 transition-colors disabled:opacity-40"'
);
// Fix approve button too (likely emerald) - mute it
lt = lt.replace(/text-emerald-600 dark:text-emerald-400 hover:bg-emerald-50 dark:hover:bg-emerald-500\/10/g,
    'text-teal-600 dark:text-teal-400 hover:bg-teal-50/60 dark:hover:bg-teal-500/10');
lt = lt.replace(/text-rose-600 dark:text-rose-400 hover:bg-rose-50 dark:hover:bg-rose-500\/10/g,
    'text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-700/50');
fs.writeFileSync('src/components/LeaveTable.jsx', lt);
console.log('Fixed LeaveTable');

// Fix ReimbursementTable action buttons
let rt = fs.readFileSync('src/components/ReimbursementTable.jsx', 'utf8');
rt = rt.replace(
    /className="rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 px-3 py-1\.5 text-xs font-bold text-rose-600 dark:text-rose-400 hover:bg-rose-50 dark:hover:bg-rose-500\/10 transition-colors shadow-sm disabled:opacity-50"/g,
    'className="rounded-lg border border-slate-200 dark:border-slate-700 bg-transparent px-3 py-1.5 text-xs font-semibold text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-700/50 transition-colors disabled:opacity-40"'
);
rt = rt.replace(/text-rose-600 dark:text-rose-400 hover:bg-rose-50 dark:hover:bg-rose-500\/10/g,
    'text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-700/50');
fs.writeFileSync('src/components/ReimbursementTable.jsx', rt);
console.log('Fixed ReimbursementTable');

// Fix EmployeeDashboard progress bar track bg-white -> dark-aware
let ed = fs.readFileSync('src/pages/EmployeeDashboard.jsx', 'utf8');
ed = ed.replace(
    'className="mt-2 h-2 rounded-full bg-white"',
    'className="mt-2 h-2 rounded-full bg-slate-200 dark:bg-slate-700"'
);
// Also soften LeaveCard metric colors if they are bright
fs.writeFileSync('src/pages/EmployeeDashboard.jsx', ed);
console.log('Fixed EmployeeDashboard');

// Fix AdminPanel - mute the role-change select row colors and heading colors
let ap = fs.readFileSync('src/pages/AdminPanel.jsx', 'utf8');
// Soften action button (Remove) - already good, but fix row text
ap = ap.replace(/font-semibold text-slate-800/g, 'font-semibold text-slate-700 dark:text-slate-200');
ap = ap.replace(/"table-cell font-semibold text-slate-700 dark:text-slate-200"/g, '"table-cell font-semibold text-slate-800 dark:text-slate-100"');
fs.writeFileSync('src/pages/AdminPanel.jsx', ap);
console.log('Fixed AdminPanel');
