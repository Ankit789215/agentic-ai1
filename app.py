#!/usr/bin/env python3
"""
APK ML Detection Web UI - Flask application for visual APK analysis
"""

import os
import sys
import json
import time
import base64
import tempfile
import shutil
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for
from werkzeug.utils import secure_filename

from apk_ml_trainer import APKMLTrainer
from apk_predictor import predict_apk
from advanced_apk_analyzer import AdvancedAPKAnalyzer
from fraud_prevention_system import validate_upload_security, get_security_report, is_ip_blocked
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

def get_available_models():
    """Get list of available ML models"""
    try:
        trainer = APKMLTrainer()
        if trainer.load_models():
            return list(trainer.models.keys()) if hasattr(trainer, 'models') else ['NeuralNetwork']
        return []
    except Exception as e:
        print(f"Error getting models: {e}")
        return []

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
        # Defensive: handle empty data and missing columns
        if not data:
            return {
                'total_analyzed': 0,
                'modded_count': 0,
                'clean_count': 0,
                'avg_risk_score': 0,
                'message': 'No evidence data found.'
            }
        df = pd.DataFrame(data)
        if 'risk_score' not in df.columns:
            df['risk_score'] = 0
        stats = {
            'total_analyzed': len(df),
            'modded_count': int((df['risk_score'] > 0.5).sum()),
            'clean_count': int((df['risk_score'] <= 0.5).sum()),
            'avg_risk_score': float(df['risk_score'].mean()) if len(df) > 0 else 0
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
    """Handle APK file upload with comprehensive security validation"""
    # Get client information
    user_ip = request.remote_addr
    user_agent = request.headers.get('User-Agent', '')
    
    # Check if IP is blocked
    if is_ip_blocked(user_ip):
        return jsonify({'error': 'Access denied'}), 403
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Get file size for security validation
        file_size = os.path.getsize(filepath)
        
        # Comprehensive security validation
        security_validation = validate_upload_security(filepath, file_size, user_ip, user_agent)
        
        if not security_validation['is_valid']:
            # Remove the file if validation failed
            os.remove(filepath)
            return jsonify({
                'error': 'Security validation failed',
                'details': security_validation['errors'],
                'risk_level': security_validation['risk_level']
            }), 400
        
        try:
            # Analyze the APK
            trainer = APKMLTrainer()
            if not trainer.load_models():
                    os.remove(filepath)
                    return jsonify({'error': 'ML models not found. Please train models first.', 'message': 'Upload failed: No trained ML models found.'}), 500
            
            # Get prediction - use the first available model
            available_models = get_available_models()
            if not available_models:
                    os.remove(filepath)
                    return jsonify({'error': 'No ML models available. Please train models first.', 'message': 'Upload failed: No available ML models.'}), 500
            
            model_name = available_models[0]
            result = trainer.predict(filepath, model_name)
            
            if result:
                # Save analysis result with security information
                analysis_data = {
                    'filename': filename,
                    'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
                    'prediction': result['prediction'],
                    'confidence': result['confidence'],
                    'probabilities': result['probability'],
                    'filepath': filepath,
                    'security': {
                        'risk_level': security_validation['risk_level'],
                        'warnings': security_validation['warnings'],
                        'security_flags': security_validation['security_flags']
                    }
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
                    os.remove(filepath)
                    return jsonify({'error': 'Analysis failed', 'message': 'Upload failed: APK analysis did not return a result.'}), 500
                
        except Exception as e:
                os.remove(filepath)
                return jsonify({'error': f'Analysis error: {str(e)}', 'message': 'Upload failed due to an internal error.'}), 500
    else:
            return jsonify({'error': 'Invalid file type. Please upload APK files only.', 'message': 'Upload failed: Only APK files are allowed.'}), 400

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
        
        # Get prediction - use the first available model
        available_models = get_available_models()
        if not available_models:
            return jsonify({'error': 'No ML models available. Please train models first.'}), 500
        
        model_name = available_models[0]
        result = trainer.predict(filepath, model_name)
        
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

@app.route('/models')
def get_models():
    """Get available ML models"""
    models = get_available_models()
    return jsonify({
        'available_models': models,
        'count': len(models)
    })

@app.route('/security')
def get_security_info():
    """Get security information and statistics"""
    try:
        security_report = get_security_report()
        return jsonify({
            'success': True,
            'security_report': security_report
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/train', methods=['POST'])
def train_models():
    """Train ML models"""
    try:
        import subprocess
        import sys
        
        # Run training in a separate process to avoid blocking
        result = subprocess.run([
            sys.executable, 'train_apk_models.py'
        ], capture_output=True, text=True, timeout=300)  # 5 minute timeout
        
        if result.returncode == 0:
            return jsonify({
                'success': True, 
                'message': 'Models trained successfully',
                'output': result.stdout
            })
        else:
            return jsonify({
                'error': f'Training failed: {result.stderr}',
                'output': result.stdout
            }), 500
            
    except subprocess.TimeoutExpired:
        return jsonify({'error': 'Training timed out. Please try again.'}), 500
    except Exception as e:
        return jsonify({'error': f'Training failed: {str(e)}'}), 500

@app.route('/advanced_analysis/<filename>')
def advanced_analysis(filename):
    """Perform advanced analysis on uploaded APK"""
    try:
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        
        # Perform advanced analysis
        analyzer = AdvancedAPKAnalyzer()
        results = analyzer.analyze_apk(file_path)
        
        return jsonify({
            'success': True,
            'analysis': results
        })
        
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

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
        'prediction_chart': plotly.utils.PlotlyJSONEncoder().encode(pred_fig),
        'confidence_chart': plotly.utils.PlotlyJSONEncoder().encode(conf_fig),
        'time_chart': plotly.utils.PlotlyJSONEncoder().encode(time_fig) if time_fig else None
    })

if __name__ == '__main__':
    print("🚀 Starting APK ML Detection Web UI...")
    print("📊 Dashboard: http://localhost:5000")
    print("🔍 Upload APK files for analysis")
    print("📈 View visualizations and statistics")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
