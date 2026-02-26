import re

file_path = r'd:\Employee Leave Management System\src\pages\EmployeeDashboard.jsx'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Imports
content = content.replace(
    'import api from "../services/api";', 
    'import api from "../services/api";\nimport toast from "react-hot-toast";\nimport { AnimatePresence, motion } from "framer-motion";\nimport { Inbox, Clock, CheckCircle2, CalendarCheck, FileText, FileSearch, Banknote, Landmark } from "lucide-react";'
)

# 2. Toasts replacing errors for Leave
content = re.sub(r'setLeaveError\(\s*"(.*?)"\s*\);', r'toast.error("\1");', content)
content = re.sub(r'setLeaveError\(\s*(requestError[^;]+?)\s*\);', r'toast.error(\1);', content)
content = re.sub(r'setLeaveSuccess\(\s*"(.*?)"\s*\);', r'toast.success("\1");', content)

# 3. Toasts for Reimbursement
content = re.sub(r'setReimbursementError\(\s*"(.*?)"\s*\);', r'toast.error("\1");', content)
content = re.sub(r'setReimbursementError\(\s*(requestError[^;]+?)\s*\);', r'toast.error(\1);', content)
content = re.sub(r'setReimbursementSuccess\(\s*"(.*?)"\s*\);', r'toast.success("\1");', content)

# Remove the inline error divs near bottom
content = re.sub(r'\{\s*leaveSuccess.*?\:\s*null\s*\}', '', content, flags=re.DOTALL)
content = re.sub(r'\{\s*leaveError.*?\:\s*null\s*\}', '', content, flags=re.DOTALL)
content = re.sub(r'\{\s*reimbursementSuccess.*?\:\s*null\s*\}', '', content, flags=re.DOTALL)
content = re.sub(r'\{\s*reimbursementError.*?\:\s*null\s*\}', '', content, flags=re.DOTALL)

# Update LeaveCards to use lucide icons
content = content.replace('icon="TR"', 'icon={<Inbox size={18}/>}')
content = content.replace('icon="PD"', 'icon={<Clock size={18}/>}')
content = content.replace('icon="AP"', 'icon={<CheckCircle2 size={18}/>}')
content = content.replace('icon="BL"', 'icon={<CalendarCheck size={18}/>}')
content = content.replace('icon="RC"', 'icon={<FileText size={18}/>}')
content = content.replace('icon="PC"', 'icon={<FileSearch size={18}/>}')
content = content.replace('icon="AA"', 'icon={<Banknote size={18}/>}')
content = content.replace('icon="PA"', 'icon={<Landmark size={18}/>}')

# Add progress prop to balance Card
content = content.replace(
    '''title="Balance"
            value={leaveSummary.remainingDays}
            accentClass="text-brand-700"
            subtitle={`${policy.annualLimitDays} annual day(s)`}
            icon={<CalendarCheck size={18}/>}''',
    '''title="Balance"
            value={leaveSummary.remainingDays}
            accentClass="text-brand-700"
            subtitle={`${policy.annualLimitDays} annual day(s)`}
            icon={<CalendarCheck size={18}/>}
            progress={balanceUtilization}
            isLow={leaveSummary.remainingDays <= 5}'''
)

content = content.replace(
    '<h2 className="mt-2 page-title">Welcome back, {user.name}</h2>',
    '<motion.h2 \n                initial={{ opacity: 0, y: 10 }}\n                animate={{ opacity: 1, y: 0 }}\n                transition={{ duration: 0.4 }}\n                className="mt-2 page-title font-extrabold flex items-center gap-2">\n                <span className="opacity-70 dark:text-slate-400 font-medium">Good Morning,</span> {user.name} 👋\n              </motion.h2>'
)

# Replace the specific forms with AnimatePresence
content = content.replace(
    '{showLeaveForm ? (',
    '<AnimatePresence>\n          {showLeaveForm && ('
)
content = content.replace(
    '</form>\n          ) : null}',
    '</motion.form>\n          )}\n          </AnimatePresence>'
)
content = content.replace(
    '{showReimbursementForm ? (',
    '<AnimatePresence>\n          {showReimbursementForm && ('
)

# Convert <form ...> to <motion.form ... animate={...}>
content = content.replace(
    '<form\n              className="mt-6 grid',
    '<motion.form\n              initial={{ opacity: 0, height: 0, overflow: "hidden" }}\n              animate={{ opacity: 1, height: "auto", overflow: "visible" }}\n              exit={{ opacity: 0, height: 0, overflow: "hidden" }}\n              transition={{ duration: 0.3 }}\n              className="mt-6 grid'
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
