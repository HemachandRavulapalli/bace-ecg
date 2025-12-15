import { ArrowRight, Activity } from 'lucide-react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';

export default function HeroSection() {
    return (
        <section className="pt-32 pb-20 px-6 max-w-6xl mx-auto flex flex-col md:flex-row items-center gap-12">
            <div className="flex-1 space-y-8">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.5 }}
                >
                    <div className="inline-flex items-center gap-2 px-3 py-1 bg-teal-50 text-primary rounded-full text-sm font-medium mb-6">
                        <Activity className="w-4 h-4" />
                        <span>AI-Powered Cardiology Research Tool</span>
                    </div>
                    <h1 className="text-5xl font-bold text-textPrimary dark:text-white leading-tight mb-4">
                        AI-Assisted <span className="text-primary">6-Lead ECG</span> Interpretation
                    </h1>
                    <p className="text-lg text-textSecondary dark:text-slate-400 leading-relaxed max-w-lg">
                        Upload or explore a sample Kardia 6-Lead ECG and receive instant AI-based rhythm analysis, identifying Arrhythmias with deep learning precision.
                    </p>
                </motion.div>

                <motion.div
                    className="flex flex-wrap gap-4"
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.5, delay: 0.2 }}
                >
                    <Link
                        to="/analyze"
                        className="px-6 py-3 bg-primary text-white rounded-lg font-semibold shadow-lg shadow-teal-500/20 hover:bg-teal-600 transition-all flex items-center gap-2"
                    >
                        Upload Your ECG
                        <ArrowRight className="w-4 h-4" />
                    </Link>
                    <Link
                        to="/sample"
                        className="px-6 py-3 border border-border dark:border-slate-700 text-textPrimary dark:text-white rounded-lg font-semibold hover:bg-gray-50 dark:hover:bg-slate-800 transition-all"
                    >
                        Try Sample ECG
                    </Link>
                </motion.div>
            </div>

            <motion.div
                className="flex-1 relative"
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ duration: 0.7 }}
            >
                <div className="absolute inset-0 bg-gradient-to-tr from-teal-100/30 to-blue-100/30 rounded-full blur-3xl" />
                <div className="relative bg-white dark:bg-slate-800 border border-border dark:border-slate-700 rounded-xl shadow-xl p-6">
                    <div className="flex items-center justify-between mb-4 border-b border-border dark:border-slate-700 pb-4">
                        <div className="flex items-center gap-3">
                            <div className="w-10 h-10 bg-teal-50 dark:bg-teal-900/30 rounded-lg flex items-center justify-center text-primary">
                                <Activity />
                            </div>
                            <div>
                                <h3 className="font-semibold text-textPrimary dark:text-white">Analysis Report</h3>
                                <p className="text-xs text-textSecondary dark:text-slate-400">ID: #8392-KF</p>
                            </div>
                        </div>
                        <span className="px-2 py-1 bg-green-50 dark:bg-green-900/30 text-success text-xs font-bold rounded">CONFIRMED</span>
                    </div>
                    {/* Decorative Waveform Placeholder */}
                    <div className="h-40 bg-gray-50 dark:bg-slate-900 rounded mb-4 overflow-hidden relative">
                        <svg viewBox="0 0 400 100" className="w-full h-full text-primary opacity-80" fill="none" stroke="currentColor" strokeWidth="2">
                            <path d="M0 50 L20 50 L30 20 L40 80 L50 50 L80 50 L90 20 L100 80 L110 50 L140 50 L150 20 L160 80 L170 50 L200 50 L210 20 L220 80 L230 50 L260 50 L270 20 L280 80 L290 50 L320 50 L330 20 L340 80 L350 50 L400 50" />
                        </svg>
                    </div>
                    <div className="space-y-3">
                        <div className="flex justify-between text-sm">
                            <span className="text-textSecondary dark:text-slate-400">Heart Rate</span>
                            <span className="font-semibold dark:text-white">72 BPM</span>
                        </div>
                        <div className="flex justify-between text-sm">
                            <span className="text-textSecondary dark:text-slate-400">Rhythm</span>
                            <span className="font-semibold text-primary">Normal Sinus Rhythm</span>
                        </div>
                    </div>
                </div>
            </motion.div>
        </section>
    );
}
