import re

# ------------- MANAGER DASHBOARD -------------
file_path_manager = r'd:\Employee Leave Management System\src\pages\ManagerDashboard.jsx'

with open(file_path_manager, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Imports
content = content.replace(
    'import api from "../services/api";', 
    'import api from "../services/api";\nimport toast from "react-hot-toast";\nimport { AnimatePresence, motion } from "framer-motion";\nimport { Inbox, Clock, CheckCircle2, XCircle, XOctagon, FileText, FileSearch, Banknote, Landmark, FileCheck, FileX } from "lucide-react";'
)

# 2. Toasts replacing errors
content = re.sub(r'setError\(\s*"(.*?)"\s*\);', r'toast.error("\1");', content)
content = re.sub(r'setError\(\s*(requestError[^;]+?)\s*\);', r'toast.error(\1);', content)
content = re.sub(r'setSuccess\(\s*"(.*?)"\s*\);', r'toast.success("\1");', content)
content = re.sub(r'setSuccess\(\s*(.*?)\s*\);', r'toast.success(\1);', content)

# Remove the inline error divs near bottom
content = re.sub(r'\{\s*success.*?\:\s*null\s*\}', '', content, flags=re.DOTALL)
content = re.sub(r'\{\s*error.*?\:\s*null\s*\}', '', content, flags=re.DOTALL)

# Update LeaveCards to use lucide icons
content = content.replace('icon="PL"', 'icon={<Clock size={18}/>}')
content = content.replace('icon="AL"', 'icon={<CheckCircle2 size={18}/>}')
content = content.replace('icon="RL"', 'icon={<XCircle size={18}/>}')
content = content.replace('icon="CL"', 'icon={<XOctagon size={18}/>}')
content = content.replace('icon="PC"', 'icon={<FileSearch size={18}/>}')
content = content.replace('icon="AC"', 'icon={<FileCheck size={18}/>}')
content = content.replace('icon="RC"', 'icon={<FileX size={18}/>}')
content = content.replace('icon="PA"', 'icon={<Landmark size={18}/>}')

content = content.replace(
    '<h2 className="mt-2 page-title">Team Leave and Reimbursements</h2>',
    '<motion.h2 \n                initial={{ opacity: 0, y: 10 }}\n                animate={{ opacity: 1, y: 0 }}\n                transition={{ duration: 0.4 }}\n                className="mt-2 page-title font-extrabold flex items-center gap-2">\n                <span className="opacity-70 dark:text-slate-400 font-medium">Hello,</span> {user.name} 👋\n              </motion.h2>'
)

with open(file_path_manager, 'w', encoding='utf-8') as f:
    f.write(content)


# ------------- ADMIN PANEL -------------
file_path_admin = r'd:\Employee Leave Management System\src\pages\AdminPanel.jsx'

with open(file_path_admin, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Imports
content = content.replace(
    'import api from "../services/api";', 
    'import api from "../services/api";\nimport toast from "react-hot-toast";\nimport { AnimatePresence, motion } from "framer-motion";\nimport { Inbox, Clock, CheckCircle2, XCircle, XOctagon, FileText, FileSearch, Banknote, Landmark, FileCheck, FileX, CreditCard } from "lucide-react";'
)

# 2. Toasts replacing errors
content = re.sub(r'setError\(\s*"(.*?)"\s*\);', r'toast.error("\1");', content)
content = re.sub(r'setError\(\s*(requestError[^;]+?)\s*\);', r'toast.error(\1);', content)
content = re.sub(r'setSuccess\(\s*"(.*?)"\s*\);', r'toast.success("\1");', content)
content = re.sub(r'setSuccess\(\s*(.*?)\s*\);', r'toast.success(\1);', content)

# Remove the inline error divs near bottom
content = re.sub(r'\{\s*success.*?\:\s*null\s*\}', '', content, flags=re.DOTALL)
content = re.sub(r'\{\s*error.*?\:\s*null\s*\}', '', content, flags=re.DOTALL)

# Update LeaveCards to use lucide icons
content = content.replace('icon="PL"', 'icon={<Clock size={18}/>}')
content = content.replace('icon="AL"', 'icon={<CheckCircle2 size={18}/>}')
content = content.replace('icon="RL"', 'icon={<XCircle size={18}/>}')
content = content.replace('icon="CL"', 'icon={<XOctagon size={18}/>}')
content = content.replace('icon="PC"', 'icon={<FileSearch size={18}/>}')
content = content.replace('icon="AC"', 'icon={<FileCheck size={18}/>}')
content = content.replace('icon="RC"', 'icon={<FileX size={18}/>}')
content = content.replace('icon="TC"', 'icon={<CreditCard size={18}/>}')

content = content.replace(
    '<h2 className="mt-2 page-title">User, Leave and Reimbursement Operations</h2>',
    '<motion.h2 \n                initial={{ opacity: 0, y: 10 }}\n                animate={{ opacity: 1, y: 0 }}\n                transition={{ duration: 0.4 }}\n                className="mt-2 page-title font-extrabold flex items-center gap-2">\n                <span className="opacity-70 dark:text-slate-400 font-medium">Hello,</span> Admin {user.name} 👋\n              </motion.h2>'
)

content = content.replace(
    '<div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/50 px-4">',
    '<AnimatePresence>\n        {showCreateModal && (\n        <motion.div initial={{opacity:0}} animate={{opacity:1}} exit={{opacity:0}} className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/50 backdrop-blur-sm px-4">'
)
content = content.replace(
    '<div className="card w-full max-w-md p-6">',
    '<motion.div initial={{scale:0.95, opacity:0}} animate={{scale:1, opacity:1}} exit={{scale:0.95, opacity:0}} className="card w-full max-w-md p-6">'
)
content = content.replace(
    '</form>\n          </div>\n        </div>\n      ) : null}',
    '</form>\n          </motion.div>\n        </motion.div>\n        )}\n        </AnimatePresence>'
)

with open(file_path_admin, 'w', encoding='utf-8') as f:
    f.write(content)
