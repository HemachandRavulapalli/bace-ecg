import { useState } from 'react';
import { Document, Page, pdfjs } from 'react-pdf';
import Zoom from 'react-medium-image-zoom';
import 'react-medium-image-zoom/dist/styles.css';
import 'react-pdf/dist/Page/AnnotationLayer.css';
import 'react-pdf/dist/Page/TextLayer.css';
import { ZoomIn, FileText } from 'lucide-react';

// Set worker structure
pdfjs.GlobalWorkerOptions.workerSrc = `//unpkg.com/pdfjs-dist@${pdfjs.version}/build/pdf.worker.min.mjs`;

export default function ECGViewer({ file, fileUrl }) {
    const [numPages, setNumPages] = useState(null);
    const isPdf = file?.type === 'application/pdf' || fileUrl?.endsWith('.pdf');

    function onDocumentLoadSuccess({ numPages }) {
        setNumPages(numPages);
    }

    return (
        <div className="bg-gray-100 rounded-xl border border-border overflow-hidden relative min-h-[400px] flex items-center justify-center">
            {!file && !fileUrl ? (
                <div className="text-textSecondary flex flex-col items-center gap-2">
                    <FileText className="w-8 h-8 opacity-50" />
                    <span>No signal loaded</span>
                </div>
            ) : (
                <div className="w-full h-full p-4 overflow-auto">
                    {isPdf ? (
                        <Document
                            file={file || fileUrl}
                            onLoadSuccess={onDocumentLoadSuccess}
                            className="flex flex-col items-center gap-4"
                        >
                            {Array.from(new Array(numPages), (el, index) => (
                                <Page
                                    key={`page_${index + 1}`}
                                    pageNumber={index + 1}
                                    renderTextLayer={false}
                                    renderAnnotationLayer={false}
                                    width={800}
                                    className="shadow-md"
                                />
                            ))}
                        </Document>
                    ) : (
                        <Zoom>
                            <img
                                src={file ? URL.createObjectURL(file) : fileUrl}
                                alt="ECG Signal"
                                className="max-w-full h-auto rounded shadow-sm mx-auto"
                            />
                        </Zoom>
                    )}
                </div>
            )}

            <div className="absolute top-4 right-4 bg-white/80 backdrop-blur px-3 py-1 rounded-full text-xs font-medium shadow-sm flex items-center gap-1">
                <ZoomIn className="w-3 h-3" />
                {isPdf ? 'Scroll to Zoom' : 'Click to Zoom'}
            </div>
        </div>
    );
}
