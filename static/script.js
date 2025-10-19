// AI-Powered APK Detection Dashboard JavaScript
// Modern, elegant interface with warm design and smooth animations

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
                
                // Perform advanced analysis
                await this.performAdvancedAnalysis(result.filename);
                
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
            const response = await fetch('/train', { 
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                }
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const result = await response.json();

            if (result.success) {
                this.showToast('Models trained successfully!', 'success');
                // Refresh stats after training
                this.refreshStats();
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

    async performAdvancedAnalysis(filename) {
        try {
            this.showToast('Performing advanced analysis...', 'info');
            
            const response = await fetch(`/advanced_analysis/${filename}`);
            if (!response.ok) {
                throw new Error(`Advanced analysis failed: ${response.status}`);
            }

            const result = await response.json();
            if (result.success) {
                this.displayAdvancedAnalysis(result.analysis);
                this.showToast('Advanced analysis completed!', 'success');
            } else {
                throw new Error(result.error || 'Advanced analysis failed');
            }
        } catch (error) {
            console.error('Advanced analysis error:', error);
            this.showToast(`Advanced analysis failed: ${error.message}`, 'error');
        }
    }

    displayAdvancedAnalysis(analysis) {
        const advancedSection = document.getElementById('advanced-analysis');
        advancedSection.style.display = 'block';

        // Display static analysis
        this.displayStaticAnalysis(analysis.static_analysis);
        
        // Display ML-specific features
        this.displayMLAnalysis(analysis.ml_specific_features);
        
        // Display metadata
        this.displayMetadataAnalysis(analysis.metadata_features);
        
        // Display advanced features
        this.displayAdvancedFeatures(analysis.advanced_features);
        
        // Display risk assessment
        this.displayRiskAssessment(analysis.risk_assessment);
    }

    displayStaticAnalysis(staticAnalysis) {
        // Permissions
        const permissions = staticAnalysis.permissions;
        document.getElementById('permissions-info').innerHTML = `
            <p><strong>Total Permissions:</strong> ${permissions.total_permissions}</p>
            <p><strong>Sensitive Permissions:</strong> ${permissions.sensitive_count}</p>
            <p><strong>ML-Related Permissions:</strong> ${permissions.ml_related_permissions.length}</p>
            ${permissions.sensitive_permissions.length > 0 ? 
                `<p><strong>Sensitive:</strong> ${permissions.sensitive_permissions.join(', ')}</p>` : ''}
        `;

        // Components
        const components = staticAnalysis.activities_services;
        document.getElementById('components-info').innerHTML = `
            <p><strong>Activities:</strong> ${components.total_activities}</p>
            <p><strong>Services:</strong> ${components.total_services}</p>
            <p><strong>Receivers:</strong> ${components.total_receivers}</p>
            ${components.ml_related_components.length > 0 ? 
                `<p><strong>ML Components:</strong> ${components.ml_related_components.join(', ')}</p>` : ''}
        `;

        // API Calls
        const apiCalls = staticAnalysis.api_calls;
        document.getElementById('api-calls-info').innerHTML = `
            <p><strong>Total ML Calls:</strong> ${apiCalls.total_ml_calls}</p>
            <p><strong>Frameworks Detected:</strong> ${apiCalls.framework_detected.length}</p>
            ${apiCalls.framework_detected.length > 0 ? 
                `<p><strong>Frameworks:</strong> ${apiCalls.framework_detected.join(', ')}</p>` : ''}
        `;

        // Embedded Models
        const models = staticAnalysis.embedded_models;
        document.getElementById('models-info').innerHTML = `
            <p><strong>Total Models:</strong> ${models.total_models}</p>
            <p><strong>Total Size:</strong> ${(models.total_model_size / 1024 / 1024).toFixed(2)} MB</p>
            ${Object.keys(models.model_types).length > 0 ? 
                `<p><strong>Types:</strong> ${Object.entries(models.model_types).map(([type, count]) => `${type} (${count})`).join(', ')}</p>` : ''}
        `;
    }

    displayMLAnalysis(mlAnalysis) {
        // ML Frameworks
        const modelAnalysis = mlAnalysis.model_analysis;
        document.getElementById('ml-frameworks-info').innerHTML = `
            <p><strong>TensorFlow Lite:</strong> ${modelAnalysis.tflite_models.length} models</p>
            <p><strong>PyTorch:</strong> ${modelAnalysis.pytorch_models.length} models</p>
            <p><strong>ONNX:</strong> ${modelAnalysis.onnx_models.length} models</p>
        `;

        // Signatures
        const signatures = mlAnalysis.signature_patterns;
        document.getElementById('signatures-info').innerHTML = `
            <p><strong>TensorFlow:</strong> ${signatures.tensorflow_detected ? 'Yes' : 'No'}</p>
            <p><strong>PyTorch:</strong> ${signatures.pytorch_detected ? 'Yes' : 'No'}</p>
            <p><strong>ONNX:</strong> ${signatures.onnx_detected ? 'Yes' : 'No'}</p>
            <p><strong>ML Kit:</strong> ${signatures.mlkit_detected ? 'Yes' : 'No'}</p>
            <p><strong>Custom ML:</strong> ${signatures.custom_ml_detected ? 'Yes' : 'No'}</p>
        `;

        // Weights
        const weights = mlAnalysis.weights_analysis;
        document.getElementById('weights-info').innerHTML = `
            <p><strong>Total Weights Size:</strong> ${(weights.total_weights_size / 1024 / 1024).toFixed(2)} MB</p>
            <p><strong>Compression Ratio:</strong> ${weights.compression_ratio.toFixed(2)}</p>
            <p><strong>Sparsity:</strong> ${weights.sparsity_estimate}</p>
        `;
    }

    displayMetadataAnalysis(metadata) {
        // File Info
        const fileInfo = metadata;
        document.getElementById('file-info').innerHTML = `
            <p><strong>File Size:</strong> ${(fileInfo.apk_size / 1024 / 1024).toFixed(2)} MB</p>
            <p><strong>Package:</strong> ${fileInfo.package_info.package_name || 'Unknown'}</p>
        `;

        // Version Info
        const versionInfo = metadata.version_info;
        document.getElementById('version-info').innerHTML = `
            <p><strong>Version Code:</strong> ${versionInfo.version_code || 'Unknown'}</p>
            <p><strong>Version Name:</strong> ${versionInfo.version_name || 'Unknown'}</p>
        `;

        // Developer Info
        const developerInfo = metadata.developer_info;
        document.getElementById('developer-info').innerHTML = `
            <p><strong>Publisher:</strong> ${developerInfo.suspected_ml_publisher || 'Unknown'}</p>
        `;
    }

    displayAdvancedFeatures(advancedFeatures) {
        // Obfuscation
        const obfuscation = advancedFeatures.obfuscation_detection;
        document.getElementById('obfuscation-info').innerHTML = `
            <p><strong>Obfuscated:</strong> ${obfuscation.is_obfuscated ? 'Yes' : 'No'}</p>
            <p><strong>Entropy Score:</strong> ${obfuscation.entropy_score.toFixed(2)}</p>
        `;

        // Dynamic Loading
        const dynamicLoading = advancedFeatures.dynamic_loading_detection;
        document.getElementById('dynamic-loading-info').innerHTML = `
            <p><strong>DexClassLoader:</strong> ${dynamicLoading.dex_class_loader_used ? 'Yes' : 'No'}</p>
            <p><strong>Dynamic Downloads:</strong> ${dynamicLoading.dynamic_file_downloads ? 'Yes' : 'No'}</p>
            <p><strong>Runtime Loading:</strong> ${dynamicLoading.runtime_model_loading ? 'Yes' : 'No'}</p>
        `;

        // Evasion Techniques
        const evasion = advancedFeatures.adversarial_evasion_detection;
        document.getElementById('evasion-info').innerHTML = `
            <p><strong>Encrypted Payloads:</strong> ${evasion.encrypted_payloads ? 'Yes' : 'No'}</p>
            <p><strong>Conditional Execution:</strong> ${evasion.conditional_execution ? 'Yes' : 'No'}</p>
            <p><strong>Anti-Analysis:</strong> ${evasion.anti_analysis ? 'Yes' : 'No'}</p>
        `;
    }

    displayRiskAssessment(riskAssessment) {
        // Risk Score
        const riskLevel = riskAssessment.risk_level;
        const riskScore = riskAssessment.risk_score;
        const riskColor = riskLevel === 'HIGH' ? 'danger' : riskLevel === 'MEDIUM' ? 'warning' : 'success';
        
        document.getElementById('risk-score-info').innerHTML = `
            <p><strong>Risk Level:</strong> <span class="badge ${riskColor}">${riskLevel}</span></p>
            <p><strong>Risk Score:</strong> ${(riskScore * 100).toFixed(1)}%</p>
        `;

        // Risk Factors
        const riskFactors = riskAssessment.risk_factors;
        document.getElementById('risk-factors-info').innerHTML = `
            ${riskFactors.length > 0 ? 
                `<ul>${riskFactors.map(factor => `<li>${factor}</li>`).join('')}</ul>` : 
                '<p>No significant risk factors detected</p>'}
        `;

        // ML Confidence
        const mlConfidence = riskAssessment.ml_confidence;
        document.getElementById('ml-confidence-info').innerHTML = `
            <p><strong>ML Confidence:</strong> ${(mlConfidence * 100).toFixed(1)}%</p>
            <div class="progress-bar">
                <div class="progress-fill" style="width: ${mlConfidence * 100}%"></div>
            </div>
        `;
    }

    showAnalysisTab(tabName) {
        // Hide all tab contents
        document.querySelectorAll('.analysis-tab-content').forEach(tab => {
            tab.classList.remove('active');
        });
        
        // Remove active class from all tab buttons
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        
        // Show selected tab content
        document.getElementById(`${tabName}-analysis`).classList.add('active');
        
        // Add active class to clicked button
        event.target.classList.add('active');
    }

    showToast(message, type = 'info') {
        const container = document.getElementById('toast-container');
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        
        // Add icon based on type
        const icons = {
            success: 'fas fa-check-circle',
            error: 'fas fa-exclamation-circle',
            warning: 'fas fa-exclamation-triangle',
            info: 'fas fa-info-circle'
        };
        
        toast.innerHTML = `
            <i class="${icons[type] || icons.info}"></i>
            <span>${message}</span>
        `;

        container.appendChild(toast);

        // Auto remove after 5 seconds
        setTimeout(() => {
            toast.style.animation = 'slideInRight 0.3s ease reverse';
            setTimeout(() => {
                toast.remove();
            }, 300);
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
