import { AlertTriangle } from 'lucide-react';

export default function Disclaimer() {
    return (
        <div className="bg-blue-50 dark:bg-blue-900/20 border border-blue-100 dark:border-blue-900/30 rounded-lg p-4 flex items-start gap-3 text-sm text-textSecondary dark:text-blue-300 mt-8">
            <AlertTriangle className="w-5 h-5 text-secondary dark:text-blue-400 flex-shrink-0" />
            <p>
                <span className="font-semibold text-textPrimary dark:text-blue-200">Research Use Only:</span> This system is intended for research and educational purposes only and does not replace professional medical diagnosis. Always consult a qualified cardiologist for clinical decision-making.
            </p>
        </div>
    );
}
