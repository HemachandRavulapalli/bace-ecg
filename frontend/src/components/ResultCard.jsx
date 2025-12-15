import { CheckCircle, AlertOctagon, Activity } from 'lucide-react';
import { motion } from 'framer-motion';

export default function ResultCard({ result }) {
    if (!result) return null;

    const isNormal = result.predicted_class.toLowerCase().includes('normal');
    const confidencePercent = (result.confidence * 100).toFixed(1);

    return (
        <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            className="bg-white dark:bg-slate-800 border border-border dark:border-slate-700 rounded-xl shadow-lg overflow-hidden"
        >
            <div className={`p-6 border-b ${isNormal ? 'bg-teal-50 dark:bg-teal-900/20 border-teal-100 dark:border-teal-900/30' : 'bg-orange-50 dark:bg-orange-900/20 border-orange-100 dark:border-orange-900/30'}`}>
                <div className="flex items-center justify-between mb-2">
                    <h2 className="text-lg font-semibold text-textSecondary dark:text-slate-400 uppercase tracking-wide">Diagnosis Result</h2>
                    {isNormal ?
                        <CheckCircle className="text-success w-6 h-6" /> :
                        <AlertOctagon className="text-warning w-6 h-6" />
                    }
                </div>
                <div className="flex items-end gap-3">
                    <span className={`text-3xl font-bold ${isNormal ? 'text-primary' : 'text-orange-600 dark:text-orange-500'}`}>
                        {result.predicted_class}
                    </span>
                    <span className="text-sm font-medium bg-white dark:bg-slate-700 px-2 py-1 rounded shadow-sm text-textSecondary dark:text-slate-300 mb-1">
                        {confidencePercent}% Confidence
                    </span>
                </div>
            </div>

            <div className="p-6">
                <h3 className="text-sm font-semibold text-textPrimary dark:text-white mb-4 flex items-center gap-2">
                    <Activity className="w-4 h-4 text-secondary" />
                    Class Probabilities
                </h3>
                <div className="space-y-4">
                    {Object.entries(result.probabilities).map(([label, prob]) => {
                        const percentage = (prob * 100).toFixed(1);
                        const isDominant = label === result.predicted_class;

                        return (
                            <div key={label} className="group">
                                <div className="flex justify-between text-sm mb-1">
                                    <span className={`font-medium ${isDominant ? 'text-textPrimary dark:text-white' : 'text-textSecondary dark:text-slate-400'}`}>
                                        {label}
                                    </span>
                                    <span className="text-textSecondary dark:text-slate-400">{percentage}%</span>
                                </div>
                                <div className="h-2 bg-gray-100 dark:bg-slate-700 rounded-full overflow-hidden">
                                    <motion.div
                                        initial={{ width: 0 }}
                                        animate={{ width: `${percentage}%` }}
                                        transition={{ duration: 1, ease: "easeOut" }}
                                        className={`h-full rounded-full ${isDominant
                                            ? (isNormal ? 'bg-primary' : 'bg-orange-500')
                                            : 'bg-gray-300 group-hover:bg-gray-400 transition-colors'
                                            }`}
                                    />
                                </div>
                            </div>
                        );
                    })}
                </div>
            </div>
        </motion.div>
    );
}
