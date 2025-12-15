import { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import Navbar from '../components/Navbar';
import UploadCard from '../components/UploadCard';
import ResultCard from '../components/ResultCard';
import ECGViewer from '../components/ECGViewer';
import Disclaimer from '../components/Disclaimer';
import { ArrowLeft, RefreshCw } from 'lucide-react';
import { Link } from 'react-router-dom';

export default function Analyze() {
    const [searchParams] = useSearchParams();
    const mode = searchParams.get('mode');
    const type = searchParams.get('type') || 'pdf'; // 'pdf' or 'jpg'

    const [file, setFile] = useState(null);
    const [fileUrl, setFileUrl] = useState(null);
    const [uploading, setUploading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    useEffect(() => {
        if (mode === 'sample') {
            loadSample();
        }
    }, [mode, type]);

    const loadSample = async () => {
        try {
            setUploading(true);
            const fileName = `sample_ecg.${type}`;
            const fileType = type === 'pdf' ? 'application/pdf' : 'image/jpeg';

            const response = await fetch(`/${fileName}`);
            const blob = await response.blob();
            const sampleFile = new File([blob], fileName, { type: fileType });
            setFile(sampleFile);
            setFileUrl(`/${fileName}`);
            analyzeFile(sampleFile);
        } catch (err) {
            setError("Failed to load sample file.");
            setUploading(false);
        }
    };

    const handleFileSelect = (selectedFile) => {
        setFile(selectedFile);
        setFileUrl(URL.createObjectURL(selectedFile));
        setResult(null);
        setError(null);
        analyzeFile(selectedFile);
    };

    const analyzeFile = async (fileToAnalyze) => {
        setUploading(true);
        setError(null);

        // Artificial delay for UX perception of "Analysis"
        // await new Promise(r => setTimeout(r, 1500));

        try {
            const formData = new FormData();
            formData.append('file', fileToAnalyze);

            const apiUrl = 'http://localhost:8000';
            const response = await fetch(`${apiUrl}/predict`, {
                method: 'POST',
                body: formData,
            });

            if (!response.ok) {
                throw new Error("Analysis failed. Please try again.");
            }

            const data = await response.json();
            setResult(data);
        } catch (err) {
            setError(err.message || "An error occurred during analysis.");
        } finally {
            setUploading(false);
        }
    };

    const handleReset = () => {
        setFile(null);
        setFileUrl(null);
        setResult(null);
        setError(null);
        // Remove query param if present without reload? 
        window.history.replaceState({}, '', '/analyze');
    };

    return (
        <div className="min-h-screen bg-background dark:bg-slate-900 font-sans transition-colors duration-200">
            <Navbar />
            <div className="pt-24 pb-20 px-4 container mx-auto max-w-5xl">
                <Link to="/" className="inline-flex items-center gap-2 text-textSecondary hover:text-primary mb-6 transition-colors font-medium">
                    <ArrowLeft className="w-4 h-4" /> Back to Home
                </Link>

                <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                    {/* Left Column: Input/Viewer */}
                    <div className="space-y-6">
                        <h1 className="text-3xl font-bold text-textPrimary dark:text-white">ECG Analysis</h1>

                        {!file ? (
                            <UploadCard
                                onFileSelect={handleFileSelect}
                                uploading={uploading}
                                error={error}
                            />
                        ) : (
                            <div className="space-y-4">
                                <div className="flex items-center justify-between">
                                    <span className="text-sm font-semibold text-textSecondary dark:text-slate-400">
                                        File: {file.name}
                                    </span>
                                    <button
                                        onClick={handleReset}
                                        className="text-primary text-sm font-medium hover:underline flex items-center gap-1"
                                    >
                                        <RefreshCw className="w-3 h-3" /> Analyze New
                                    </button>
                                </div>
                                <ECGViewer file={file} fileUrl={fileUrl} />
                                {uploading && (
                                    <div className="bg-blue-50 dark:bg-blue-900/30 text-secondary dark:text-blue-400 px-4 py-3 rounded-lg text-sm flex items-center gap-2 animate-pulse">
                                        <div className="w-4 h-4 border-2 border-current border-t-transparent rounded-full animate-spin" />
                                        Processing signal...
                                    </div>
                                )}
                            </div>
                        )}
                    </div>

                    {/* Right Column: Results */}
                    <div className="space-y-6">
                        {result ? (
                            <ResultCard result={result} />
                        ) : (
                            !uploading && (
                                <div className="h-full bg-white dark:bg-slate-800 border border-dashed border-border dark:border-slate-700 rounded-xl flex flex-col items-center justify-center text-textSecondary dark:text-slate-400 p-10 opacity-60">
                                    <h3 className="text-lg font-medium">Analysis Pending</h3>
                                    <p className="text-sm text-center mt-2 max-w-md">
                                        Upload an ECG file to see the diagnosis and detailed lead analysis here.
                                    </p>
                                </div>
                            )
                        )}
                    </div>
                </div>

                <Disclaimer />
            </div>
        </div>
    );
}
