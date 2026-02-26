import re

file_path = r'd:\Employee Leave Management System\src\pages\Login.jsx'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Make sure toast is used for error optionally, or just leave it.
# Let's add motion and toast
content = content.replace(
    'import { useAuth } from "../context/AuthContext";',
    'import { useAuth } from "../context/AuthContext";\nimport { motion } from "framer-motion";\nimport toast from "react-hot-toast";'
)

# Replace to toast
content = re.sub(r'setError\(\s*(requestError[^;]+?)\s*\);', r'toast.error(\1);', content)

# Remove the inline error div
content = re.sub(r'\{\s*error.*?</div>\n\s*\)', '', content, flags=re.DOTALL)


# Light/Dark mode classes
content = content.replace('text-ink-900', 'text-slate-900 dark:text-white')
content = content.replace('text-slate-600', 'text-slate-600 dark:text-slate-400')
content = content.replace('text-slate-700', 'text-slate-700 dark:text-slate-300')
content = content.replace('text-slate-900', 'text-slate-900 dark:text-white')
content = content.replace('text-brand-700', 'text-indigo-600 dark:text-indigo-400')
content = content.replace('hover:text-brand-600', 'hover:text-indigo-500')
content = content.replace('bg-brand-500', 'bg-indigo-600')

# Use motion on elements
content = content.replace('<section className="card hidden p-8 md:block">', '<motion.section initial={{opacity:0, x:-20}} animate={{opacity:1, x:0}} transition={{duration:0.5}} className="card hidden p-8 md:block border-0 shadow-none bg-transparent">')

content = content.replace('<section className="card w-full p-8 animate-soft-pop">', '<motion.section initial={{opacity:0, scale:0.95}} animate={{opacity:1, scale:1}} transition={{duration:0.4}} className="card w-full p-8">')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
