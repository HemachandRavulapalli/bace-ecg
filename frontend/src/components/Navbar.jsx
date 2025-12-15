import { Activity, Moon, Sun } from 'lucide-react';
import { Link } from 'react-router-dom';
import { useTheme } from '../context/ThemeContext';

export default function Navbar() {
    const { theme, toggleTheme } = useTheme();
    return (
        <nav className="h-16 bg-white dark:bg-slate-900 border-b border-border dark:border-slate-800 fixed w-full top-0 z-50 flex items-center justify-between px-6 shadow-sm">
            <Link to="/" className="flex items-center gap-2 text-primary hover:opacity-80 transition-opacity">
                <Activity className="w-6 h-6" />
                <span className="text-xl font-bold tracking-tight text-textPrimary dark:text-white">ECG Insight AI</span>
            </Link>

            <div className="flex gap-6 text-sm font-medium text-textSecondary dark:text-slate-400 items-center">
                <Link to="/" className="hover:text-primary transition-colors">Home</Link>
                <Link to="/analyze" className="hover:text-primary transition-colors">Analyze</Link>

                <button
                    onClick={toggleTheme}
                    className="p-2 rounded-full hover:bg-gray-100 dark:hover:bg-slate-800 transition-colors text-textSecondary dark:text-slate-400"
                    aria-label="Toggle theme"
                >
                    {theme === 'light' ? <Moon className="w-5 h-5" /> : <Sun className="w-5 h-5" />}
                </button>
            </div>
        </nav>
    );
}
