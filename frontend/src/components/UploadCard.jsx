import { UploadCloud, FileType, CheckCircle } from 'lucide-react';
import { useState } from 'react';

export default function UploadCard({ onFileSelect, uploading, error }) {
    const [dragActive, setDragActive] = useState(false);

    const handleDrag = (e) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === "dragenter" || e.type === "dragover") {
            setDragActive(true);
        } else if (e.type === "dragleave") {
            setDragActive(false);
        }
    };

    const handleDrop = (e) => {
        e.preventDefault();
        e.stopPropagation();
        setDragActive(false);
        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            onFileSelect(e.dataTransfer.files[0]);
        }
    };

    const handleChange = (e) => {
        if (e.target.files && e.target.files[0]) {
            onFileSelect(e.target.files[0]);
        }
    };

    return (
        <div
            className={`relative border-2 border-dashed rounded-xl p-10 text-center transition-all duration-200 ${dragActive ? "border-primary bg-teal-50 dark:bg-teal-900/10" : "border-border dark:border-slate-700 bg-white dark:bg-slate-800"
                }`}
            onDragEnter={handleDrag}
            onDragLeave={handleDrag}
            onDragOver={handleDrag}
            onDrop={handleDrop}
        >
            <input
                id="file-upload"
                type="file"
                className="hidden"
                accept=".pdf,.png,.jpg,.jpeg"
                onChange={handleChange}
                disabled={uploading}
            />

            <div className="flex flex-col items-center gap-4">
                <div className="w-16 h-16 bg-blue-50 dark:bg-blue-900/30 rounded-full flex items-center justify-center text-secondary mb-2">
                    {uploading ? (
                        <div className="w-8 h-8 border-4 border-secondary border-t-transparent rounded-full animate-spin" />
                    ) : (
                        <UploadCloud className="w-8 h-8" />
                    )}
                </div>

                <div>
                    <h3 className="text-lg font-semibold text-textPrimary dark:text-white">
                        {uploading ? "Analyzing ECG..." : "Upload ECG File"}
                    </h3>
                    <p className="text-textSecondary dark:text-slate-400 text-sm mt-1 mb-4 max-w-xs mx-auto">
                        Drag and drop your 6-lead Kardia ECG file here, or click to browse.
                    </p>
                </div>

                <div className="flex gap-2 justify-center text-xs text-textSecondary dark:text-slate-400 uppercase tracking-wider font-medium">
                    <span className="bg-gray-100 dark:bg-slate-700 px-2 py-1 rounded flex items-center gap-1"><FileType className="w-3 h-3" /> PDF</span>
                    <span className="bg-gray-100 dark:bg-slate-700 px-2 py-1 rounded flex items-center gap-1"><FileType className="w-3 h-3" /> PNG</span>
                    <span className="bg-gray-100 dark:bg-slate-700 px-2 py-1 rounded flex items-center gap-1"><FileType className="w-3 h-3" /> JPG</span>
                </div>

                {!uploading && (
                    <label
                        htmlFor="file-upload"
                        className="mt-2 px-6 py-2.5 bg-white dark:bg-slate-700 border border-border dark:border-slate-600 rounded-lg shadow-sm text-textPrimary dark:text-white font-medium text-sm hover:bg-gray-50 dark:hover:bg-slate-600 cursor-pointer transition-colors"
                    >
                        Browse Files
                    </label>
                )}
            </div>

            {error && (
                <div className="absolute bottom-4 left-0 right-0 text-center text-xs text-red-500 font-medium animate-pulse">
                    {error}
                </div>
            )}
        </div>
    );
}
