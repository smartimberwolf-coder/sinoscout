/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    '*.html',
    'embed/*.html',
    'scripts/*.mjs'
  ],
  safelist: [
    'bg-emerald-500/20', 'text-emerald-300', 'border-emerald-500/40',
    'bg-amber-500/20', 'text-amber-300', 'border-amber-500/40',
    'bg-rose-500/20', 'text-rose-300', 'border-rose-500/40',
    'bg-teal-500/20', 'text-teal-300', 'border-teal-500/50',
    'bg-slate-950', 'text-slate-400', 'border-slate-700',
    'border-slate-800', 'bg-slate-900', 'hover:text-white',
    'text-emerald-400', 'text-teal-400', 'font-bold', 'font-semibold',
    'hidden'
  ],
  theme: {
    extend: {}
  },
  plugins: []
};
