# 🛡️ APK ML Detection System

A comprehensive AI-powered Android APK analysis system with advanced fraud prevention capabilities.

## 🚀 Features

### 🔍 **Advanced APK Analysis**
- **Static Analysis**: Permissions, activities, API calls, embedded models
- **Dynamic Analysis**: API monitoring, network traffic, resource usage
- **ML-Specific Features**: Model file analysis, signatures, weights distribution
- **Metadata Analysis**: APK size, version info, developer information
- **Security Features**: Obfuscation detection, dynamic loading analysis

### 🤖 **Machine Learning Detection**
- **Multiple ML Models**: Random Forest, Gradient Boosting, SVM, Neural Networks
- **Real-time Predictions**: Instant malware detection and risk assessment
- **Confidence Scoring**: Probability-based threat assessment
- **Model Training**: Automated model training and validation

### 🛡️ **Comprehensive Fraud Prevention**
- **File Validation**: Magic number verification, APK structure validation
- **Malware Detection**: Content analysis, suspicious pattern detection
- **Rate Limiting**: 10 uploads/hour, 50 uploads/day per IP
- **IP Blocking**: Automatic blocking of malicious actors
- **Behavior Analysis**: Bot detection, suspicious activity monitoring

### 🎨 **Modern Web Interface**
- **Elegant Design**: Warm color palette with glassmorphism effects
- **3D Animations**: Three.js powered background animations
- **Interactive Dashboard**: Real-time analytics and visualizations
- **Responsive Design**: Works on all devices and screen sizes
- **Advanced Analytics**: Interactive charts and security metrics

## 📁 Project Structure

```
apk-ml-detection/
├── 📁 src/                          # Source code
│   ├── 📁 core/                     # Core functionality
│   ├── 📁 security/                 # Security and fraud prevention
│   ├── 📁 ml/                       # Machine Learning components
│   ├── 📁 web/                      # Web application
│   └── 📁 utils/                    # Utility functions
├── 📁 tests/                        # Test files
├── 📁 docs/                         # Documentation
├── 📁 config/                       # Configuration files
├── 📁 scripts/                      # Utility scripts
└── 📄 main.py                       # Main entry point
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/apk-detection/apk-ml-detection.git
   cd apk-ml-detection
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

4. **Access the web interface**
   - Open your browser and go to: `http://localhost:5000`

## 🚀 Quick Start

### 1. **Train ML Models**
- Click "Train Models" button in the web interface
- Wait for training to complete (usually 2-5 minutes)
- Models will be automatically saved and loaded

### 2. **Analyze APK Files**
- Upload APK files using the drag-and-drop interface
- View real-time analysis results
- Check advanced analysis tabs for detailed information

### 3. **Monitor Security**
- View security dashboard at `/security` endpoint
- Monitor blocked IPs and suspicious files
- Track upload statistics and threat patterns

## 🔧 Configuration

### Security Settings
Edit `config/settings.json` to customize:
- Rate limiting thresholds
- File size limits
- Security policies
- Logging levels

### ML Model Settings
Configure model parameters in `src/ml/model_trainer.py`:
- Training data paths
- Model hyperparameters
- Cross-validation settings

## 📊 API Endpoints

### Core Endpoints
- `GET /` - Main dashboard
- `POST /upload` - Upload APK for analysis
- `GET /models` - List available ML models
- `POST /train` - Train ML models
- `GET /security` - Security dashboard
- `GET /stats` - System statistics

### Advanced Analysis
- `GET /advanced_analysis/<filename>` - Detailed APK analysis
- `GET /history` - Analysis history
- `GET /visualizations` - Interactive charts

## 🛡️ Security Features

### Fraud Prevention
- **File Validation**: Ensures only genuine APK files are processed
- **Malware Detection**: Blocks malicious files before analysis
- **Rate Limiting**: Prevents automated attacks and abuse
- **IP Blocking**: Automatically blocks repeat offenders
- **Behavior Analysis**: Detects suspicious user patterns

### Data Protection
- **Secure File Handling**: Temporary file cleanup
- **Privacy Compliance**: No personal data storage
- **Audit Logging**: Comprehensive security logs
- **Threat Intelligence**: Integration with security databases

## 🧪 Testing

Run the test suite:
```bash
# Run all tests
python -m pytest tests/

# Run specific test categories
python -m pytest tests/test_core/
python -m pytest tests/test_security/
python -m pytest tests/test_ml/
python -m pytest tests/test_web/
```

Running tests that require the web UI server
-------------------------------------------

Some tests expect a running web UI at http://localhost:5000. To start the server for tests locally or in CI, run:

```powershell
# Start the web UI server on localhost:5000
python scripts/start_test_server.py

# In a new terminal, run the tests that hit the external server
python -m pytest tests/test_web_ui.py::test_web_ui -q
```

If you'd prefer tests to start the server in-process, the repository already contains an in-process test (used previously) but CI tends to prefer explicit server lifecycle control like the script above.

## 📈 Performance

### Benchmarks
- **File Analysis**: 2-5 seconds per APK
- **Model Training**: 2-5 minutes for full training
- **Concurrent Users**: Supports 100+ simultaneous users
- **Throughput**: 1000+ APK analyses per hour

### Optimization
- **Caching**: Model and analysis result caching
- **Parallel Processing**: Multi-threaded analysis
- **Resource Management**: Efficient memory usage
- **Database Optimization**: Fast query performance

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](docs/CONTRIBUTING.md) for details.

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Documentation
- [API Documentation](docs/API_DOCUMENTATION.md)
- [Security Guide](docs/SECURITY_GUIDE.md)
- [Deployment Guide](docs/DEPLOYMENT_GUIDE.md)

### Community
- [GitHub Issues](https://github.com/apk-detection/apk-ml-detection/issues)
- [Discussions](https://github.com/apk-detection/apk-ml-detection/discussions)
- [Wiki](https://github.com/apk-detection/apk-ml-detection/wiki)

## 🎯 Roadmap

### Upcoming Features
- [ ] **Cloud Integration**: AWS/Azure deployment support
- [ ] **API Rate Limiting**: Advanced API protection
- [ ] **Mobile App**: iOS/Android companion app
- [ ] **Real-time Alerts**: Push notifications for threats
- [ ] **Machine Learning**: Enhanced ML models and algorithms

### Version History
- **v1.0.0**: Initial release with core functionality
- **v1.1.0**: Added fraud prevention system
- **v1.2.0**: Enhanced web interface and 3D animations
- **v1.3.0**: Comprehensive security features and monitoring

---

**Built with ❤️ for Android security professionals**





