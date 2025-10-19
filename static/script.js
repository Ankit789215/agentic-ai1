// APK ML Detection Dashboard JavaScript

class APKDashboard {
    constructor() {
        this.currentSection = 'dashboard';
        this.uploadQueue = [];
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadVisualizations();
        this.setupFileUpload();
        this.setupNavigation();
    }

    setupEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const section = link.getAttribute('href').substring(1);
                this.showSection(section);
            });
        });

        // File input change
        document.getElementById('file-input').addEventListener('change', (e) => {
            this.handleFileSelect(e.target.files);
        });

        // Drag and drop
        const uploadArea = document.getElementById('upload-area');
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });

        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('dragover');
        });

        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            this.handleFileSelect(e.dataTransfer.files);
        });

        // Search and filter
        document.getElementById('search-filename').addEventListener('input', (e) => {
            this.filterHistory();
        });

        document.getElementById('filter-prediction').addEventListener('change', (e) => {
            this.filterHistory();
        });
    }

    setupNavigation() {
        // Smooth scrolling for navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const targetSection = link.getAttribute('href').substring(1);
                this.showSection(targetSection);
            });
        });
    }

    showSection(sectionName) {
        // Hide all sections
        document.querySelectorAll('.section').forEach(section => {
            section.classList.remove('active');
        });

        // Show target section
        const targetSection = document.getElementById(sectionName);
        if (targetSection) {
            targetSection.classList.add('active');
        }

        // Update navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
        });
        document.querySelector(`[href="#${sectionName}"]`).classList.add('active');

        this.currentSection = sectionName;

        // Load section-specific data
        if (sectionName === 'analytics') {
            this.loadVisualizations();
        } else if (sectionName === 'history') {
            this.loadHistory();
        }
    }

    setupFileUpload() {
        const fileInput = document.getElementById('file-input');
        const uploadArea = document.getElementById('upload-area');

        // Click to upload
        uploadArea.addEventListener('click', () => {
            fileInput.click();
        });
    }

    handleFileSelect(files) {
        if (files.length === 0) return;

        // Validate files
        const validFiles = Array.from(files).filter(file => {
            const isValid = file.name.toLowerCase().endsWith('.apk');
            if (!isValid) {
                this.showToast('Invalid file type. Please select APK files only.', 'error');
            }
            return isValid;
        });

        if (validFiles.length === 0) return;

        // Upload files
        validFiles.forEach(file => {
            this.uploadFile(file);
        });
    }

    async uploadFile(file) {
        const formData = new FormData();
        formData.append('file', file);

        this.showLoading(true);
        this.showUploadProgress(0);

        try {
            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });

            const result = await response.json();

            if (result.success) {
                this.showUploadProgress(100);
                this.displayAnalysisResult(result.analysis);
                this.showToast('APK analyzed successfully!', 'success');
                this.refreshStats();
            } else {
                throw new Error(result.error || 'Upload failed');
            }
        } catch (error) {
            console.error('Upload error:', error);
            this.showToast(`Upload failed: ${error.message}`, 'error');
        } finally {
            this.showLoading(false);
            setTimeout(() => {
                this.hideUploadProgress();
            }, 2000);
        }
    }

    displayAnalysisResult(analysis) {
        const resultsContainer = document.getElementById('analysis-results');
        resultsContainer.style.display = 'block';

        const resultCard = document.createElement('div');
        resultCard.className = `result-card ${analysis.prediction}`;

        const confidencePercent = Math.round(analysis.confidence * 100);

        resultCard.innerHTML = `
            <div class="result-header">
                <div class="result-filename">${analysis.filename}</div>
                <span class="prediction-badge ${analysis.prediction}">${analysis.prediction.toUpperCase()}</span>
            </div>
            <div class="result-details">
                <p><strong>Confidence:</strong> ${confidencePercent}%</p>
                <div class="confidence-bar">
                    <div class="confidence-fill" style="width: ${confidencePercent}%"></div>
                </div>
                <p><strong>Timestamp:</strong> ${analysis.timestamp}</p>
                <div class="probabilities">
                    <h4>Detailed Probabilities:</h4>
                    ${Object.entries(analysis.probabilities).map(([key, value]) => 
                        `<p>${key}: ${Math.round(value * 100)}%</p>`
                    ).join('')}
                </div>
            </div>
        `;

        resultsContainer.appendChild(resultCard);

        // Scroll to results
        resultsContainer.scrollIntoView({ behavior: 'smooth' });
    }

    async loadVisualizations() {
        try {
            const response = await fetch('/visualize');
            const data = await response.json();

            if (data.prediction_chart) {
                const predData = JSON.parse(data.prediction_chart);
                Plotly.newPlot('prediction-chart', predData.data, predData.layout);
            }

            if (data.confidence_chart) {
                const confData = JSON.parse(data.confidence_chart);
                Plotly.newPlot('confidence-chart', confData.data, confData.layout);
            }

            if (data.time_chart) {
                const timeData = JSON.parse(data.time_chart);
                Plotly.newPlot('time-chart', timeData.data, timeData.layout);
            }
        } catch (error) {
            console.error('Error loading visualizations:', error);
            this.showToast('Failed to load visualizations', 'warning');
        }
    }

    async loadHistory() {
        try {
            const response = await fetch('/history');
            const history = await response.json();

            const tbody = document.getElementById('history-tbody');
            tbody.innerHTML = '';

            history.forEach(item => {
                const row = document.createElement('tr');
                row.className = 'history-row';
                row.innerHTML = `
                    <td>${item.filename}</td>
                    <td>
                        <span class="prediction-badge ${item.prediction || 'unknown'}">
                            ${item.prediction || 'Unknown'}
                        </span>
                    </td>
                    <td>${item.confidence ? item.confidence.toFixed(2) : 'N/A'}</td>
                    <td>${item.timestamp}</td>
                    <td>
                        <button class="btn btn-sm btn-info" onclick="dashboard.viewDetails('${item.sha256}')">
                            <i class="fas fa-eye"></i>
                        </button>
                    </td>
                `;
                tbody.appendChild(row);
            });
        } catch (error) {
            console.error('Error loading history:', error);
            this.showToast('Failed to load history', 'error');
        }
    }

    filterHistory() {
        const searchTerm = document.getElementById('search-filename').value.toLowerCase();
        const filterPrediction = document.getElementById('filter-prediction').value;

        const rows = document.querySelectorAll('.history-row');
        rows.forEach(row => {
            const filename = row.cells[0].textContent.toLowerCase();
            const prediction = row.cells[1].textContent.toLowerCase();

            const matchesSearch = filename.includes(searchTerm);
            const matchesFilter = !filterPrediction || prediction.includes(filterPrediction);

            row.style.display = matchesSearch && matchesFilter ? '' : 'none';
        });
    }

    async refreshStats() {
        try {
            const response = await fetch('/stats');
            const stats = await response.json();

            document.getElementById('total-analyzed').textContent = stats.total_analyzed || 0;
            document.getElementById('modded-count').textContent = stats.modded_count || 0;
            document.getElementById('clean-count').textContent = stats.clean_count || 0;
            document.getElementById('avg-risk').textContent = `${Math.round((stats.avg_risk_score || 0) * 100)}%`;
        } catch (error) {
            console.error('Error refreshing stats:', error);
        }
    }

    async trainModels() {
        this.showLoading(true);
        this.showToast('Training models... This may take a few minutes.', 'info');

        try {
            const response = await fetch('/train', { method: 'POST' });
            const result = await response.json();

            if (result.success) {
                this.showToast('Models trained successfully!', 'success');
            } else {
                throw new Error(result.error || 'Training failed');
            }
        } catch (error) {
            console.error('Training error:', error);
            this.showToast(`Training failed: ${error.message}`, 'error');
        } finally {
            this.showLoading(false);
        }
    }

    viewDetails(sha256) {
        this.showToast(`Viewing details for ${sha256}`, 'info');
        // Implement detailed view
    }

    showLoading(show) {
        const overlay = document.getElementById('loading-overlay');
        overlay.style.display = show ? 'flex' : 'none';
    }

    showUploadProgress(percent) {
        const progressContainer = document.getElementById('upload-progress');
        const progressFill = document.getElementById('progress-fill');
        const progressText = document.getElementById('progress-text');

        progressContainer.style.display = 'block';
        progressFill.style.width = `${percent}%`;
        progressText.textContent = percent === 100 ? 'Analysis complete!' : `Uploading... ${percent}%`;
    }

    hideUploadProgress() {
        const progressContainer = document.getElementById('upload-progress');
        progressContainer.style.display = 'none';
    }

    showToast(message, type = 'info') {
        const container = document.getElementById('toast-container');
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.textContent = message;

        container.appendChild(toast);

        // Auto remove after 5 seconds
        setTimeout(() => {
            toast.remove();
        }, 5000);
    }
}

// Global functions for HTML onclick handlers
function showUploadSection() {
    dashboard.showSection('upload');
}

function trainModels() {
    dashboard.trainModels();
}

function refreshStats() {
    dashboard.refreshStats();
}

// Initialize dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.dashboard = new APKDashboard();
});

// Auto-refresh stats every 30 seconds
setInterval(() => {
    if (window.dashboard) {
        window.dashboard.refreshStats();
    }
}, 30000);
