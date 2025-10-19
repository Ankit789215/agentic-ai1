# APK ML Detection Web UI

A modern, interactive web interface for APK malware and modification detection using machine learning.

## 🌟 Features

### 📊 Dashboard
- **Real-time Statistics**: View total analyzed APKs, modded vs clean counts, and average risk scores
- **Quick Actions**: Upload APKs, train models, and refresh statistics
- **Visual Cards**: Beautiful animated cards showing key metrics

### 🔍 APK Analysis
- **Drag & Drop Upload**: Easy file upload with drag-and-drop support
- **Real-time Analysis**: Instant ML-based analysis of uploaded APKs
- **Detailed Results**: Confidence scores, probability breakdowns, and risk assessments
- **Visual Indicators**: Color-coded results with progress bars and badges

### 📈 Analytics & Visualizations
- **Interactive Charts**: Plotly-powered visualizations
- **Prediction Distribution**: Pie charts showing modded vs clean APKs
- **Confidence Analysis**: Histograms of confidence scores
- **Trend Analysis**: Risk scores over time

### 📚 History Management
- **Analysis History**: Complete log of all analyzed APKs
- **Search & Filter**: Find specific analyses by filename or prediction
- **Detailed View**: View comprehensive analysis results

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Train ML Models (First Time Only)
```bash
python train_apk_models.py
```

### 3. Start Web UI
```bash
python run_ui.py
```

### 4. Open Browser
Navigate to: http://localhost:5000

## 🎨 UI Components

### Modern Design
- **Glassmorphism**: Frosted glass effects with backdrop blur
- **Gradient Backgrounds**: Beautiful color gradients
- **Smooth Animations**: CSS animations and transitions
- **Responsive Design**: Works on desktop, tablet, and mobile

### Interactive Elements
- **Animated Cards**: Hover effects and smooth transitions
- **Progress Bars**: Real-time upload and analysis progress
- **Toast Notifications**: Non-intrusive status messages
- **Loading States**: Visual feedback during operations

### Color Scheme
- **Primary**: Blue gradient (#667eea to #764ba2)
- **Success**: Green (#4ade80)
- **Danger**: Red (#f87171)
- **Warning**: Yellow (#fbbf24)
- **Info**: Blue (#60a5fa)

## 🔧 Technical Details

### Backend (Flask)
- **RESTful API**: Clean API endpoints for all operations
- **File Upload**: Secure file handling with validation
- **ML Integration**: Seamless integration with existing ML models
- **Data Visualization**: Plotly integration for interactive charts

### Frontend (HTML/CSS/JS)
- **Modern CSS**: Flexbox, Grid, and CSS Variables
- **JavaScript ES6+**: Modern JavaScript with classes
- **Plotly.js**: Interactive data visualizations
- **Font Awesome**: Beautiful icons throughout

### File Structure
```
├── app.py                 # Flask web application
├── run_ui.py             # UI launcher script
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── style.css         # CSS styles
│   └── script.js         # JavaScript functionality
├── uploads/              # Uploaded APK files
└── training_data/        # ML models
```

## 📱 Usage Guide

### Uploading APKs
1. Go to the **Upload** section
2. Drag and drop APK files or click to browse
3. Wait for analysis to complete
4. View detailed results with confidence scores

### Viewing Analytics
1. Navigate to the **Analytics** section
2. View interactive charts and visualizations
3. Analyze trends and patterns in your data

### Managing History
1. Go to the **History** section
2. Search and filter your analysis history
3. View detailed information for any analysis

## 🛠️ Customization

### Styling
Edit `static/style.css` to customize:
- Colors and themes
- Animations and transitions
- Layout and spacing
- Typography

### Functionality
Modify `static/script.js` to add:
- New interactive features
- Custom visualizations
- Additional API endpoints
- Enhanced user experience

### Backend
Update `app.py` to:
- Add new API endpoints
- Integrate additional ML models
- Add new data sources
- Enhance security features

## 🔒 Security Features

- **File Validation**: Only APK files are accepted
- **Size Limits**: 500MB maximum file size
- **Secure Uploads**: Files are validated and sanitized
- **Error Handling**: Comprehensive error handling and user feedback

## 📊 Performance

- **Fast Analysis**: Optimized ML model loading and prediction
- **Efficient Uploads**: Streaming file uploads with progress tracking
- **Caching**: Smart caching of analysis results
- **Responsive**: Smooth performance across all devices

## 🐛 Troubleshooting

### Common Issues

1. **Models Not Found**
   ```bash
   python train_apk_models.py
   ```

2. **Dependencies Missing**
   ```bash
   pip install -r requirements.txt
   ```

3. **Port Already in Use**
   - Change port in `app.py` or `run_ui.py`
   - Kill existing process: `netstat -ano | findstr :5000`

4. **Upload Fails**
   - Check file size (max 500MB)
   - Ensure file is valid APK
   - Check uploads directory permissions

### Debug Mode
Run with debug enabled:
```bash
python app.py
```

## 🚀 Future Enhancements

- **Real-time Notifications**: WebSocket support for live updates
- **Batch Processing**: Upload multiple APKs simultaneously
- **Advanced Analytics**: More sophisticated visualizations
- **API Documentation**: Swagger/OpenAPI documentation
- **User Authentication**: Multi-user support with login
- **Export Features**: Download analysis reports
- **Mobile App**: Native mobile application

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the console logs
3. Ensure all dependencies are installed
4. Verify ML models are trained

---

**Enjoy analyzing APKs with your new web interface! 🎉**



