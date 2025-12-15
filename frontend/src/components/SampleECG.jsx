import { FileText, ArrowRight } from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import { useState } from 'react';
import ECGViewer from './ECGViewer';

export default function SampleECG() {
    const navigate = useNavigate();
    const [selectedType, setSelectedType] = useState('pdf'); // 'pdf' or 'jpg'

    const sampleUrl = selectedType === 'pdf' ? "/sample_ecg.pdf" : "/sample_ecg.jpg";

    const handleAnalyze = async () => {
        navigate(`/analyze?mode=sample&type=${selectedType}`);
    };

    return (
        <div className="bg-white dark:bg-slate-800 border border-border dark:border-slate-700 rounded-xl p-8 shadow-sm">
            <div className="flex flex-col md:flex-row gap-8 items-start">
                <div className="flex-1 space-y-4">
                    <div className="flex items-center gap-2 text-primary font-semibold">
                        <FileText className="w-5 h-5" />
                        <h3>Reference Material</h3>
                    </div>
                    <h2 className="text-2xl font-bold text-textPrimary dark:text-white">Understanding the 6-Lead Report</h2>
                    <p className="text-textSecondary dark:text-slate-400 leading-relaxed">
                        This sample shows a typical 6-lead ECG output from a Kardia mobile device.
                        The AI model analyzes leads I, II, III, aVR, aVL, and aVF to detect abnormalities.
                        Use this sample to verify the system's accuracy on known datum.
                    </p>

                    <div className="flex gap-4 py-2">
                        <button
                            onClick={() => setSelectedType('pdf')}
                            className={`px-3 py-1.5 rounded-md text-sm font-medium transition-colors ${selectedType === 'pdf'
                                ? 'bg-primary text-white shadow-sm'
                                : 'bg-gray-100 dark:bg-slate-700 text-textSecondary dark:text-slate-300 hover:bg-gray-200 dark:hover:bg-slate-600'
                                }`}
                        >
                            Sample PDF
                        </button>
                        <button
                            onClick={() => setSelectedType('jpg')}
                            className={`px-3 py-1.5 rounded-md text-sm font-medium transition-colors ${selectedType === 'jpg'
                                ? 'bg-primary text-white shadow-sm'
                                : 'bg-gray-100 dark:bg-slate-700 text-textSecondary dark:text-slate-300 hover:bg-gray-200 dark:hover:bg-slate-600'
                                }`}
                        >
                            Sample JPG
                        </button>
                    </div>

                    <button
                        onClick={handleAnalyze}
                        className="inline-flex items-center gap-2 text-primary font-semibold hover:text-teal-700 transition-colors mt-2"
                    >
                        Analyze {selectedType.toUpperCase()} Sample <ArrowRight className="w-4 h-4" />
                    </button>
                </div>

                <div className="flex-1 w-full">
                    <div className="border border-border dark:border-slate-700 rounded-lg overflow-hidden shadow-sm">
                        <div className="bg-gray-50 dark:bg-slate-900 border-b border-border dark:border-slate-700 px-4 py-2 text-xs font-medium text-textSecondary dark:text-slate-400 text-center">
                            Preview: sample_ecg.{selectedType}
                        </div>
                        <div className="h-64 relative">
                            <ECGViewer fileUrl={sampleUrl} />
                            {/* Overlay to Prevent Interaction/Hint at interactivity */}
                            <div className="absolute inset-0 bg-gradient-to-t from-white/50 dark:from-slate-900/50 to-transparent pointer-events-none" />
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
