#!/usr/bin/env python3
"""
APK ML Detection Web UI - Flask application for visual APK analysis
"""

import os
import json
import time
import base64
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for
from werkzeug.utils import secure_filename
import tempfile
import shutil
from apk_ml_trainer import APKMLTrainer
from apk_predictor import predict_apk
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from io import BytesIO
import plotly.graph_objs as go
import plotly.utils

app = Flask(__name__)
app.config['SECRET_KEY'] = 'apk-ml-detection-2024'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max file size

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'apk'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_analysis_history():
    """Get analysis history from evidence directory"""
    evidence_dir = Path("appshield_evidence")
    history = []
    
    if evidence_dir.exists():
        for json_file in evidence_dir.glob("*.json"):
            try:
                with open(json_file, 'r') as f:
                    data = json.load(f)
                    history.append({
                        'filename': data.get('filename', 'Unknown'),
                        'sha256': data.get('sha256', 'Unknown'),
                        'timestamp': data.get('timestamp', 'Unknown'),
                        'indicators': data.get('indicators', []),
                        'risk_score': data.get('risk_score', 0)
                    })
            except Exception as e:
                print(f"Error reading {json_file}: {e}")
    
    return sorted(history, key=lambda x: x.get('timestamp', ''), reverse=True)

def create_visualization_data():
    """Create data for visualizations"""
    evidence_dir = Path("appshield_evidence")
    
    if not evidence_dir.exists():
        return None
    
    # Read all evidence files
    data = []
    for json_file in evidence_dir.glob("*.json"):
        try:
            with open(json_file, 'r') as f:
                evidence = json.load(f)
                data.append(evidence)
        except Exception as e:
            print(f"Error reading {json_file}: {e}")
    
    if not data:
        return None
    
    # Create DataFrame for analysis
    df = pd.DataFrame(data)
    
    # Calculate statistics
    stats = {
        'total_analyzed': len(df),
        'modded_count': len(df[df.get('risk_score', 0) > 0.5]) if 'risk_score' in df.columns else 0,
        'clean_count': len(df[df.get('risk_score', 0) <= 0.5]) if 'risk_score' in df.columns else 0,
        'avg_risk_score': df['risk_score'].mean() if 'risk_score' in df.columns else 0
    }
    
    return stats

@app.route('/')
def index():
    """Main dashboard page"""
    history = get_analysis_history()
    stats = create_visualization_data()
    
    return render_template('index.html', 
                         history=history[:10],  # Show last 10 analyses
                         stats=stats)

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle APK file upload and analysis"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Analyze the APK
            trainer = APKMLTrainer()
            if not trainer.load_models():
                return jsonify({'error': 'ML models not found. Please train models first.'}), 500
            
            # Get prediction
            result = trainer.predict(filepath, 'RandomForest')
            
            if result:
                # Save analysis result
                analysis_data = {
                    'filename': filename,
                    'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
                    'prediction': result['prediction'],
                    'confidence': result['confidence'],
                    'probabilities': result['probability'],
                    'filepath': filepath
                }
                
                # Save to evidence directory
                evidence_dir = Path("appshield_evidence")
                evidence_dir.mkdir(exist_ok=True)
                
                evidence_file = evidence_dir / f"{filename}_analysis.json"
                with open(evidence_file, 'w') as f:
                    json.dump(analysis_data, f, indent=2)
                
                return jsonify({
                    'success': True,
                    'analysis': analysis_data
                })
            else:
                return jsonify({'error': 'Analysis failed'}), 500
                
        except Exception as e:
            return jsonify({'error': f'Analysis error: {str(e)}'}), 500
    else:
        return jsonify({'error': 'Invalid file type. Please upload APK files only.'}), 400

@app.route('/analyze/<filename>')
def analyze_file(filename):
    """Analyze a specific file"""
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    if not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 404
    
    try:
        trainer = APKMLTrainer()
        if not trainer.load_models():
            return jsonify({'error': 'ML models not found'}), 500
        
        result = trainer.predict(filepath, 'RandomForest')
        
        if result:
            return jsonify({
                'success': True,
                'analysis': {
                    'filename': filename,
                    'prediction': result['prediction'],
                    'confidence': result['confidence'],
                    'probabilities': result['probability']
                }
            })
        else:
            return jsonify({'error': 'Analysis failed'}), 500
            
    except Exception as e:
        return jsonify({'error': f'Analysis error: {str(e)}'}), 500

@app.route('/history')
def history():
    """Get analysis history"""
    history = get_analysis_history()
    return jsonify(history)

@app.route('/stats')
def stats():
    """Get statistics for dashboard"""
    stats = create_visualization_data()
    return jsonify(stats)

@app.route('/train')
def train_models():
    """Train ML models"""
    try:
        from train_apk_models import main as train_main
        train_main()
        return jsonify({'success': True, 'message': 'Models trained successfully'})
    except Exception as e:
        return jsonify({'error': f'Training failed: {str(e)}'}), 500

@app.route('/visualize')
def visualize():
    """Create visualization charts"""
    evidence_dir = Path("appshield_evidence")
    
    if not evidence_dir.exists():
        return jsonify({'error': 'No data available for visualization'}), 404
    
    # Read analysis data
    data = []
    for json_file in evidence_dir.glob("*_analysis.json"):
        try:
            with open(json_file, 'r') as f:
                analysis = json.load(f)
                data.append(analysis)
        except Exception as e:
            print(f"Error reading {json_file}: {e}")
    
    if not data:
        return jsonify({'error': 'No analysis data found'}), 404
    
    # Create visualizations
    df = pd.DataFrame(data)
    
    # Prediction distribution
    pred_counts = df['prediction'].value_counts()
    pred_fig = go.Figure(data=[go.Pie(labels=pred_counts.index, values=pred_counts.values)])
    pred_fig.update_layout(title="Prediction Distribution")
    
    # Confidence distribution
    conf_fig = go.Figure(data=[go.Histogram(x=df['confidence'], nbinsx=20)])
    conf_fig.update_layout(title="Confidence Score Distribution", xaxis_title="Confidence", yaxis_title="Count")
    
    # Risk score over time (if available)
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        time_fig = go.Figure(data=[go.Scatter(x=df['timestamp'], y=df['confidence'], mode='markers')])
        time_fig.update_layout(title="Confidence Over Time", xaxis_title="Time", yaxis_title="Confidence")
    else:
        time_fig = None
    
    return jsonify({
        'prediction_chart': plotly.utils.plotlyJSONEncoder.encode(pred_fig),
        'confidence_chart': plotly.utils.plotlyJSONEncoder.encode(conf_fig),
        'time_chart': plotly.utils.plotlyJSONEncoder.encode(time_fig) if time_fig else None
    })

if __name__ == '__main__':
    print("🚀 Starting APK ML Detection Web UI...")
    print("📊 Dashboard: http://localhost:5000")
    print("🔍 Upload APK files for analysis")
    print("📈 View visualizations and statistics")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
