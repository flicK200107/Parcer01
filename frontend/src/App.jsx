import { useState, useEffect } from 'react'
import { Upload, FileText, CheckCircle2, AlertCircle, Loader2, Search, ExternalLink } from 'lucide-react'
import { motion, AnimatePresence } from 'framer-motion'
import './App.css'

const API_BASE = "http://localhost:8000"

function App() {
    const [file, setFile] = useState(null)
    const [taskId, setTaskId] = useState(null)
    const [status, setStatus] = useState(null)
    const [isUploading, setIsUploading] = useState(false)
    const [isPolling, setIsPolling] = useState(false)

    const handleFileChange = (e) => {
        if (e.target.files[0]) {
            setFile(e.target.files[0])
        }
    }

    const uploadFile = async () => {
        if (!file) return
        setIsUploading(true)

        const formData = new FormData()
        formData.append('file', file)

        try {
            const response = await fetch(`${API_BASE}/upload`, {
                method: 'POST',
                body: formData,
            })
            const data = await response.json()
            setTaskId(data.task_id)
            setIsPolling(true)
        } catch (error) {
            console.error("Upload failed", error)
        } finally {
            setIsUploading(false)
        }
    }

    useEffect(() => {
        let interval
        if (isPolling && taskId) {
            interval = setInterval(async () => {
                try {
                    const response = await fetch(`${API_BASE}/task/${taskId}`)
                    const data = await response.json()
                    setStatus(data)
                    if (data.status === 'SUCCESS' || data.status === 'FAILURE') {
                        setIsPolling(false)
                        clearInterval(interval)
                    }
                } catch (error) {
                    console.error("Polling failed", error)
                }
            }, 2000)
        }
        return () => clearInterval(interval)
    }, [isPolling, taskId])

    const renderStatus = () => {
        if (!status) return null

        const isSuccess = status.status === 'SUCCESS'
        const result = status.result

        return (
            <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="results-container glass"
            >
                <div className="results-header">
                    <h3>Extraction Results</h3>
                    <span className={`status-badge ${status.status.toLowerCase()}`}>{status.status}</span>
                </div>

                {isSuccess && result ? (
                    <div className="results-content">
                        <div className="confidence-score">
                            <div className="score-label">Confidence</div>
                            <div className="score-value">{(result.confidence * 100).toFixed(0)}%</div>
                            <div className="score-bar-bg">
                                <motion.div
                                    initial={{ width: 0 }}
                                    animate={{ width: `${result.confidence * 100}%` }}
                                    className="score-bar-fill"
                                    style={{ background: result.confidence > 0.8 ? '#10b981' : '#f59e0b' }}
                                />
                            </div>
                        </div>

                        <div className="data-grid">
                            <div className="data-item">
                                <label>Address</label>
                                <div>{result.address}</div>
                            </div>
                            <div className="data-item">
                                <label>Usage</label>
                                <div>{result.usage}</div>
                            </div>
                            <div className="data-item">
                                <label>Area</label>
                                <div>{result.area} sqm</div>
                            </div>
                            <div className="data-item">
                                <label>Price/sqm</label>
                                <div>{result.price_sqm} €</div>
                            </div>
                        </div>

                        {result.issues && result.issues.length > 0 && (
                            <div className="issues-list">
                                <label>Detected Issues</label>
                                {result.issues.map((issue, idx) => (
                                    <div key={idx} className="issue-item">
                                        <AlertCircle size={14} /> {issue}
                                    </div>
                                ))}
                            </div>
                        )}
                    </div>
                ) : (
                    <div className="loading-placeholder">
                        <Loader2 className="spinner" />
                        <p>Processing document using AI...</p>
                    </div>
                )}
            </motion.div>
        )
    }

    return (
        <div className="app-wrapper">
            <nav className="navbar animate-fade-in">
                <div className="logo">
                    <span className="logo-icon">NAI</span>
                    <span className="logo-text">Apollo Parser</span>
                </div>
            </nav>

            <main className="container">
                <section className="hero animate-fade-in">
                    <h1>Intelligent <span className="gradient-text">Real Estate</span> Extraction</h1>
                    <p>Automate your exposure analysis with institutional-grade AI accuracy.</p>
                </section>

                <section className="upload-section animate-fade-in" style={{ animationDelay: '0.2s' }}>
                    <div className={`dropzone glass ${file ? 'has-file' : ''}`}>
                        <input type="file" id="fileInput" onChange={handleFileChange} accept=".pdf,.pptx" />
                        <label htmlFor="fileInput">
                            <div className="upload-icon-wrapper">
                                {isUploading ? <Loader2 className="spinner" /> : <Upload />}
                            </div>
                            {file ? (
                                <div className="file-info">
                                    <FileText className="primary-color" />
                                    <span>{file.name}</span>
                                </div>
                            ) : (
                                <div className="upload-prompt">
                                    <strong>Click to upload</strong> or drag and drop
                                    <span>PDF or PPTX exposures (Max 50MB)</span>
                                </div>
                            )}
                        </label>
                    </div>

                    <button
                        className="process-btn"
                        onClick={uploadFile}
                        disabled={!file || isUploading || isPolling}
                    >
                        {isUploading ? 'Uploading...' : isPolling ? 'Processing...' : 'Start Extraction'}
                    </button>
                </section>

                <AnimatePresence>
                    {taskId && renderStatus()}
                </AnimatePresence>
            </main>

            <footer className="footer animate-fade-in">
                <p>&copy; 2026 NAI Apollo • AI Documentation Systems</p>
            </footer>
        </div>
    )
}

export default App
