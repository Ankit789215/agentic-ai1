#!/usr/bin/env python3
"""
Advanced APK Analyzer - Comprehensive ML Detection Features
Includes static analysis, dynamic analysis, ML-specific features, and advanced detection
"""

import os
import json
import zipfile
import xml.etree.ElementTree as ET
import hashlib
import struct
import re
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import numpy as np
from collections import Counter
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AdvancedAPKAnalyzer:
    """Advanced APK analyzer with comprehensive ML detection features"""
    
    def __init__(self):
        self.analysis_results = {}
        
        # ML Framework signatures
        self.ml_frameworks = {
            'tensorflow_lite': [
                'org.tensorflow.lite.Interpreter',
                'org.tensorflow.lite.Tensor',
                'org.tensorflow.lite.Model',
                'org.tensorflow.lite.gpu.GpuDelegate'
            ],
            'pytorch_mobile': [
                'org.pytorch.Module',
                'org.pytorch.Tensor',
                'org.pytorch.IValue',
                'org.pytorch.LiteModuleLoader'
            ],
            'ml_kit': [
                'com.google.mlkit.vision',
                'com.google.mlkit.common',
                'com.google.mlkit.nl',
                'com.google.mlkit.translate'
            ],
            'onnx': [
                'onnxruntime',
                'ai.onnxruntime',
                'com.microsoft.onnxruntime'
            ],
            'coreml': [
                'com.apple.coreml',
                'apple.coreml'
            ]
        }
        
        # Sensitive permissions
        self.sensitive_permissions = [
            'INTERNET', 'READ_PHONE_STATE', 'CAMERA', 'RECORD_AUDIO',
            'ACCESS_FINE_LOCATION', 'ACCESS_COARSE_LOCATION', 'READ_CONTACTS',
            'READ_SMS', 'WRITE_EXTERNAL_STORAGE', 'READ_EXTERNAL_STORAGE',
            'ACCESS_NETWORK_STATE', 'ACCESS_WIFI_STATE', 'BLUETOOTH',
            'BLUETOOTH_ADMIN', 'VIBRATE', 'WAKE_LOCK', 'SYSTEM_ALERT_WINDOW'
        ]
        
        # ML-related file extensions
        self.ml_file_extensions = ['.tflite', '.pt', '.pth', '.onnx', '.mlmodel', '.pb', '.h5', '.json']
        
        # Native ML libraries
        self.ml_native_libs = [
            'libtensorflowlite.so', 'libpytorch_jni.so', 'libonnxruntime.so',
            'libcoreml.so', 'libopencv_java.so', 'libcaffe2.so'
        ]

    def analyze_apk(self, apk_path: str) -> Dict[str, Any]:
        """Comprehensive APK analysis"""
        logger.info(f"Starting advanced analysis of {apk_path}")
        
        self.analysis_results = {
            'file_info': self._analyze_file_info(apk_path),
            'static_analysis': self._static_analysis(apk_path),
            'ml_specific_features': self._ml_specific_analysis(apk_path),
            'metadata_features': self._metadata_analysis(apk_path),
            'advanced_features': self._advanced_analysis(apk_path),
            'risk_assessment': {}
        }
        
        # Calculate overall risk score
        self.analysis_results['risk_assessment'] = self._calculate_risk_score()
        
        return self.analysis_results

    def _analyze_file_info(self, apk_path: str) -> Dict[str, Any]:
        """Basic file information analysis"""
        file_info = {
            'file_path': apk_path,
            'file_name': os.path.basename(apk_path),
            'file_size': os.path.getsize(apk_path),
            'file_hash': self._calculate_file_hash(apk_path),
            'is_zip_valid': self._is_valid_zip(apk_path)
        }
        return file_info

    def _static_analysis(self, apk_path: str) -> Dict[str, Any]:
        """Static analysis features"""
        static_results = {
            'permissions': self._analyze_permissions(apk_path),
            'activities_services': self._analyze_activities_services(apk_path),
            'api_calls': self._analyze_api_calls(apk_path),
            'embedded_models': self._analyze_embedded_models(apk_path),
            'native_libraries': self._analyze_native_libraries(apk_path),
            'code_complexity': self._analyze_code_complexity(apk_path)
        }
        return static_results

    def _analyze_permissions(self, apk_path: str) -> Dict[str, Any]:
        """Analyze requested permissions"""
        permissions_info = {
            'total_permissions': 0,
            'sensitive_permissions': [],
            'sensitive_count': 0,
            'ml_related_permissions': [],
            'permission_combinations': []
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                # Extract AndroidManifest.xml
                manifest_data = apk.read('AndroidManifest.xml')
                
                # Parse permissions (simplified - would need proper AXML parsing in production)
                manifest_text = manifest_data.decode('utf-8', errors='ignore')
                
                # Count permissions
                permission_pattern = r'android\.permission\.([A-Z_]+)'
                permissions = re.findall(permission_pattern, manifest_text)
                
                permissions_info['total_permissions'] = len(permissions)
                permissions_info['sensitive_permissions'] = [
                    perm for perm in permissions if perm in self.sensitive_permissions
                ]
                permissions_info['sensitive_count'] = len(permissions_info['sensitive_permissions'])
                
                # ML-related permissions
                ml_permissions = ['CAMERA', 'RECORD_AUDIO', 'INTERNET', 'ACCESS_FINE_LOCATION']
                permissions_info['ml_related_permissions'] = [
                    perm for perm in permissions if perm in ml_permissions
                ]
                
        except Exception as e:
            logger.error(f"Error analyzing permissions: {e}")
            
        return permissions_info

    def _analyze_activities_services(self, apk_path: str) -> Dict[str, Any]:
        """Analyze declared activities and services"""
        activities_info = {
            'total_activities': 0,
            'total_services': 0,
            'total_receivers': 0,
            'ml_related_components': [],
            'background_services': []
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                manifest_data = apk.read('AndroidManifest.xml')
                manifest_text = manifest_data.decode('utf-8', errors='ignore')
                
                # Count components
                activities_info['total_activities'] = len(re.findall(r'<activity', manifest_text))
                activities_info['total_services'] = len(re.findall(r'<service', manifest_text))
                activities_info['total_receivers'] = len(re.findall(r'<receiver', manifest_text))
                
                # Look for ML-related components
                ml_patterns = [
                    r'mlkit', r'tensorflow', r'pytorch', r'onnx', r'inference',
                    r'model', r'prediction', r'classification'
                ]
                
                for pattern in ml_patterns:
                    if re.search(pattern, manifest_text, re.IGNORECASE):
                        activities_info['ml_related_components'].append(pattern)
                        
        except Exception as e:
            logger.error(f"Error analyzing activities/services: {e}")
            
        return activities_info

    def _analyze_api_calls(self, apk_path: str) -> Dict[str, Any]:
        """Analyze API calls for ML frameworks"""
        api_info = {
            'ml_framework_calls': {},
            'total_ml_calls': 0,
            'framework_detected': []
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                # Look for ML framework signatures in DEX files
                for file_info in apk.filelist:
                    if file_info.filename.endswith('.dex'):
                        dex_data = apk.read(file_info.filename)
                        dex_text = dex_data.decode('utf-8', errors='ignore')
                        
                        for framework, signatures in self.ml_frameworks.items():
                            calls = []
                            for signature in signatures:
                                if signature in dex_text:
                                    calls.append(signature)
                            
                            if calls:
                                api_info['ml_framework_calls'][framework] = calls
                                api_info['framework_detected'].append(framework)
                                api_info['total_ml_calls'] += len(calls)
                                
        except Exception as e:
            logger.error(f"Error analyzing API calls: {e}")
            
        return api_info

    def _analyze_embedded_models(self, apk_path: str) -> Dict[str, Any]:
        """Analyze embedded ML model files"""
        models_info = {
            'model_files': [],
            'total_models': 0,
            'model_types': {},
            'total_model_size': 0,
            'model_locations': []
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                for file_info in apk.filelist:
                    file_ext = os.path.splitext(file_info.filename)[1].lower()
                    
                    if file_ext in self.ml_file_extensions:
                        model_info = {
                            'filename': file_info.filename,
                            'size': file_info.file_size,
                            'type': file_ext,
                            'location': file_info.filename
                        }
                        
                        models_info['model_files'].append(model_info)
                        models_info['total_models'] += 1
                        models_info['total_model_size'] += file_info.file_size
                        models_info['model_locations'].append(file_info.filename)
                        
                        # Count by type
                        if file_ext not in models_info['model_types']:
                            models_info['model_types'][file_ext] = 0
                        models_info['model_types'][file_ext] += 1
                        
        except Exception as e:
            logger.error(f"Error analyzing embedded models: {e}")
            
        return models_info

    def _analyze_native_libraries(self, apk_path: str) -> Dict[str, Any]:
        """Analyze native libraries for ML frameworks"""
        native_info = {
            'total_libs': 0,
            'ml_libs': [],
            'lib_architectures': [],
            'ml_lib_count': 0
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                for file_info in apk.filelist:
                    if file_info.filename.startswith('lib/') and file_info.filename.endswith('.so'):
                        native_info['total_libs'] += 1
                        
                        lib_name = os.path.basename(file_info.filename)
                        native_info['lib_architectures'].append(
                            file_info.filename.split('/')[1] if '/' in file_info.filename else 'unknown'
                        )
                        
                        # Check for ML libraries
                        for ml_lib in self.ml_native_libs:
                            if ml_lib in lib_name:
                                native_info['ml_libs'].append(lib_name)
                                native_info['ml_lib_count'] += 1
                                break
                                
        except Exception as e:
            logger.error(f"Error analyzing native libraries: {e}")
            
        return native_info

    def _analyze_code_complexity(self, apk_path: str) -> Dict[str, Any]:
        """Analyze code complexity and patterns"""
        complexity_info = {
            'estimated_classes': 0,
            'estimated_methods': 0,
            'has_obfuscation': False,
            'entropy_score': 0.0,
            'suspicious_patterns': []
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                total_entropy = 0
                file_count = 0
                
                for file_info in apk.filelist:
                    if file_info.filename.endswith('.dex'):
                        dex_data = apk.read(file_info.filename)
                        
                        # Simple entropy calculation
                        entropy = self._calculate_entropy(dex_data)
                        total_entropy += entropy
                        file_count += 1
                        
                        # Check for obfuscation patterns
                        if entropy > 7.5:  # High entropy suggests obfuscation
                            complexity_info['has_obfuscation'] = True
                            
                        # Look for suspicious patterns
                        dex_text = dex_data.decode('utf-8', errors='ignore')
                        if 'DexClassLoader' in dex_text:
                            complexity_info['suspicious_patterns'].append('Dynamic loading detected')
                        if 'encrypt' in dex_text.lower():
                            complexity_info['suspicious_patterns'].append('Encryption detected')
                            
                if file_count > 0:
                    complexity_info['entropy_score'] = total_entropy / file_count
                    
                # Estimate classes and methods (very rough)
                complexity_info['estimated_classes'] = file_count * 50  # Rough estimate
                complexity_info['estimated_methods'] = file_count * 200  # Rough estimate
                
        except Exception as e:
            logger.error(f"Error analyzing code complexity: {e}")
            
        return complexity_info

    def _ml_specific_analysis(self, apk_path: str) -> Dict[str, Any]:
        """ML-specific feature analysis"""
        ml_info = {
            'model_analysis': self._analyze_model_files(apk_path),
            'signature_patterns': self._detect_signature_patterns(apk_path),
            'weights_analysis': self._analyze_weights_distribution(apk_path)
        }
        return ml_info

    def _analyze_model_files(self, apk_path: str) -> Dict[str, Any]:
        """Detailed analysis of model files"""
        model_analysis = {
            'tflite_models': [],
            'pytorch_models': [],
            'onnx_models': [],
            'model_metadata': {}
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                for file_info in apk.filelist:
                    if file_info.filename.endswith('.tflite'):
                        tflite_info = self._analyze_tflite_model(apk.read(file_info.filename))
                        model_analysis['tflite_models'].append(tflite_info)
                    elif file_info.filename.endswith(('.pt', '.pth')):
                        pytorch_info = self._analyze_pytorch_model(apk.read(file_info.filename))
                        model_analysis['pytorch_models'].append(pytorch_info)
                    elif file_info.filename.endswith('.onnx'):
                        onnx_info = self._analyze_onnx_model(apk.read(file_info.filename))
                        model_analysis['onnx_models'].append(onnx_info)
                        
        except Exception as e:
            logger.error(f"Error analyzing model files: {e}")
            
        return model_analysis

    def _analyze_tflite_model(self, model_data: bytes) -> Dict[str, Any]:
        """Analyze TensorFlow Lite model"""
        tflite_info = {
            'size': len(model_data),
            'has_tflite_signature': False,
            'estimated_layers': 0,
            'quantization': 'unknown'
        }
        
        # Check for TensorFlow Lite signature
        if b'tflite' in model_data or b'subgraph' in model_data:
            tflite_info['has_tflite_signature'] = True
            
        # Rough layer estimation based on file size
        if len(model_data) > 1000000:  # > 1MB
            tflite_info['estimated_layers'] = 'large'
        elif len(model_data) > 100000:  # > 100KB
            tflite_info['estimated_layers'] = 'medium'
        else:
            tflite_info['estimated_layers'] = 'small'
            
        return tflite_info

    def _analyze_pytorch_model(self, model_data: bytes) -> Dict[str, Any]:
        """Analyze PyTorch model"""
        pytorch_info = {
            'size': len(model_data),
            'has_pytorch_signature': False,
            'estimated_parameters': 0
        }
        
        # Check for PyTorch pickle signature
        if b'pytorch' in model_data.lower() or b'torch' in model_data.lower():
            pytorch_info['has_pytorch_signature'] = True
            
        # Rough parameter estimation
        pytorch_info['estimated_parameters'] = len(model_data) // 4  # Rough estimate
        
        return pytorch_info

    def _analyze_onnx_model(self, model_data: bytes) -> Dict[str, Any]:
        """Analyze ONNX model"""
        onnx_info = {
            'size': len(model_data),
            'has_onnx_signature': False,
            'version': 'unknown'
        }
        
        # Check for ONNX signature
        if b'onnx' in model_data.lower():
            onnx_info['has_onnx_signature'] = True
            
        return onnx_info

    def _detect_signature_patterns(self, apk_path: str) -> Dict[str, Any]:
        """Detect ML framework signature patterns"""
        signatures = {
            'tensorflow_detected': False,
            'pytorch_detected': False,
            'onnx_detected': False,
            'mlkit_detected': False,
            'custom_ml_detected': False
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                for file_info in apk.filelist:
                    if file_info.filename.endswith('.dex'):
                        dex_data = apk.read(file_info.filename)
                        dex_text = dex_data.decode('utf-8', errors='ignore')
                        
                        if 'tensorflow' in dex_text.lower():
                            signatures['tensorflow_detected'] = True
                        if 'pytorch' in dex_text.lower():
                            signatures['pytorch_detected'] = True
                        if 'onnx' in dex_text.lower():
                            signatures['onnx_detected'] = True
                        if 'mlkit' in dex_text.lower():
                            signatures['mlkit_detected'] = True
                        if any(pattern in dex_text.lower() for pattern in ['inference', 'model', 'prediction']):
                            signatures['custom_ml_detected'] = True
                            
        except Exception as e:
            logger.error(f"Error detecting signature patterns: {e}")
            
        return signatures

    def _analyze_weights_distribution(self, apk_path: str) -> Dict[str, Any]:
        """Analyze model weights distribution (simplified)"""
        weights_info = {
            'total_weights_size': 0,
            'compression_ratio': 0.0,
            'sparsity_estimate': 'unknown'
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                total_size = 0
                model_count = 0
                
                for file_info in apk.filelist:
                    if any(file_info.filename.endswith(ext) for ext in self.ml_file_extensions):
                        total_size += file_info.file_size
                        model_count += 1
                        
                weights_info['total_weights_size'] = total_size
                if model_count > 0:
                    weights_info['compression_ratio'] = total_size / (model_count * 1024 * 1024)  # Rough ratio
                    
        except Exception as e:
            logger.error(f"Error analyzing weights distribution: {e}")
            
        return weights_info

    def _metadata_analysis(self, apk_path: str) -> Dict[str, Any]:
        """Metadata features analysis"""
        metadata = {
            'apk_size': os.path.getsize(apk_path),
            'version_info': {},
            'developer_info': {},
            'package_info': {}
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                manifest_data = apk.read('AndroidManifest.xml')
                manifest_text = manifest_data.decode('utf-8', errors='ignore')
                
                # Extract version info
                version_match = re.search(r'versionCode="(\d+)"', manifest_text)
                if version_match:
                    metadata['version_info']['version_code'] = version_match.group(1)
                    
                version_name_match = re.search(r'versionName="([^"]+)"', manifest_text)
                if version_name_match:
                    metadata['version_info']['version_name'] = version_name_match.group(1)
                    
                # Extract package info
                package_match = re.search(r'package="([^"]+)"', manifest_text)
                if package_match:
                    metadata['package_info']['package_name'] = package_match.group(1)
                    
                # Check for known ML app publishers
                ml_publishers = ['google', 'tensorflow', 'pytorch', 'microsoft', 'apple']
                package_name = metadata['package_info'].get('package_name', '').lower()
                for publisher in ml_publishers:
                    if publisher in package_name:
                        metadata['developer_info']['suspected_ml_publisher'] = publisher
                        break
                        
        except Exception as e:
            logger.error(f"Error analyzing metadata: {e}")
            
        return metadata

    def _advanced_analysis(self, apk_path: str) -> Dict[str, Any]:
        """Advanced features analysis"""
        advanced = {
            'obfuscation_detection': self._detect_obfuscation(apk_path),
            'dynamic_loading_detection': self._detect_dynamic_loading(apk_path),
            'adversarial_evasion_detection': self._detect_adversarial_evasion(apk_path)
        }
        return advanced

    def _detect_obfuscation(self, apk_path: str) -> Dict[str, Any]:
        """Detect code obfuscation"""
        obfuscation = {
            'is_obfuscated': False,
            'entropy_score': 0.0,
            'method_name_patterns': [],
            'class_name_patterns': []
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                total_entropy = 0
                file_count = 0
                
                for file_info in apk.filelist:
                    if file_info.filename.endswith('.dex'):
                        dex_data = apk.read(file_info.filename)
                        entropy = self._calculate_entropy(dex_data)
                        total_entropy += entropy
                        file_count += 1
                        
                        # High entropy suggests obfuscation
                        if entropy > 7.5:
                            obfuscation['is_obfuscated'] = True
                            
                if file_count > 0:
                    obfuscation['entropy_score'] = total_entropy / file_count
                    
        except Exception as e:
            logger.error(f"Error detecting obfuscation: {e}")
            
        return obfuscation

    def _detect_dynamic_loading(self, apk_path: str) -> Dict[str, Any]:
        """Detect dynamic loading patterns"""
        dynamic_loading = {
            'dex_class_loader_used': False,
            'dynamic_file_downloads': False,
            'runtime_model_loading': False
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                for file_info in apk.filelist:
                    if file_info.filename.endswith('.dex'):
                        dex_data = apk.read(file_info.filename)
                        dex_text = dex_data.decode('utf-8', errors='ignore')
                        
                        if 'DexClassLoader' in dex_text:
                            dynamic_loading['dex_class_loader_used'] = True
                        if 'download' in dex_text.lower() and 'model' in dex_text.lower():
                            dynamic_loading['dynamic_file_downloads'] = True
                        if 'load' in dex_text.lower() and 'model' in dex_text.lower():
                            dynamic_loading['runtime_model_loading'] = True
                            
        except Exception as e:
            logger.error(f"Error detecting dynamic loading: {e}")
            
        return dynamic_loading

    def _detect_adversarial_evasion(self, apk_path: str) -> Dict[str, Any]:
        """Detect adversarial evasion techniques"""
        evasion = {
            'encrypted_payloads': False,
            'conditional_execution': False,
            'timing_anomalies': False,
            'anti_analysis': False
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                for file_info in apk.filelist:
                    if file_info.filename.endswith('.dex'):
                        dex_data = apk.read(file_info.filename)
                        dex_text = dex_data.decode('utf-8', errors='ignore')
                        
                        # Check for evasion patterns
                        if 'encrypt' in dex_text.lower():
                            evasion['encrypted_payloads'] = True
                        if 'if' in dex_text and 'debug' in dex_text.lower():
                            evasion['conditional_execution'] = True
                        if 'emulator' in dex_text.lower() or 'root' in dex_text.lower():
                            evasion['anti_analysis'] = True
                            
        except Exception as e:
            logger.error(f"Error detecting adversarial evasion: {e}")
            
        return evasion

    def _calculate_risk_score(self) -> Dict[str, Any]:
        """Calculate overall risk score based on all features"""
        risk_factors = []
        risk_score = 0.0
        
        # Static analysis risk factors
        static = self.analysis_results.get('static_analysis', {})
        
        # High number of sensitive permissions
        sensitive_count = static.get('permissions', {}).get('sensitive_count', 0)
        if sensitive_count > 10:
            risk_factors.append('High number of sensitive permissions')
            risk_score += 0.2
            
        # ML framework usage
        ml_calls = static.get('api_calls', {}).get('total_ml_calls', 0)
        if ml_calls > 5:
            risk_factors.append('Extensive ML framework usage')
            risk_score += 0.15
            
        # Embedded models
        model_count = static.get('embedded_models', {}).get('total_models', 0)
        if model_count > 3:
            risk_factors.append('Multiple embedded ML models')
            risk_score += 0.1
            
        # Native ML libraries
        ml_libs = static.get('native_libraries', {}).get('ml_lib_count', 0)
        if ml_libs > 2:
            risk_factors.append('Multiple ML native libraries')
            risk_score += 0.1
            
        # Advanced features risk
        advanced = self.analysis_results.get('advanced_features', {})
        
        # Obfuscation
        if advanced.get('obfuscation_detection', {}).get('is_obfuscated', False):
            risk_factors.append('Code obfuscation detected')
            risk_score += 0.2
            
        # Dynamic loading
        dynamic = advanced.get('dynamic_loading_detection', {})
        if any(dynamic.values()):
            risk_factors.append('Dynamic loading patterns detected')
            risk_score += 0.15
            
        # Adversarial evasion
        evasion = advanced.get('adversarial_evasion_detection', {})
        if any(evasion.values()):
            risk_factors.append('Adversarial evasion techniques detected')
            risk_score += 0.2
            
        # Normalize risk score
        risk_score = min(risk_score, 1.0)
        
        # Determine risk level
        if risk_score >= 0.7:
            risk_level = 'HIGH'
        elif risk_score >= 0.4:
            risk_level = 'MEDIUM'
        else:
            risk_level = 'LOW'
            
        return {
            'risk_score': risk_score,
            'risk_level': risk_level,
            'risk_factors': risk_factors,
            'ml_confidence': self._calculate_ml_confidence()
        }

    def _calculate_ml_confidence(self) -> float:
        """Calculate confidence that this APK uses ML"""
        ml_indicators = 0
        total_indicators = 0
        
        static = self.analysis_results.get('static_analysis', {})
        
        # API calls
        ml_calls = static.get('api_calls', {}).get('total_ml_calls', 0)
        if ml_calls > 0:
            ml_indicators += 1
        total_indicators += 1
        
        # Embedded models
        model_count = static.get('embedded_models', {}).get('total_models', 0)
        if model_count > 0:
            ml_indicators += 1
        total_indicators += 1
        
        # Native libraries
        ml_libs = static.get('native_libraries', {}).get('ml_lib_count', 0)
        if ml_libs > 0:
            ml_indicators += 1
        total_indicators += 1
        
        # ML-specific features
        ml_specific = self.analysis_results.get('ml_specific_features', {})
        signatures = ml_specific.get('signature_patterns', {})
        if any(signatures.values()):
            ml_indicators += 1
        total_indicators += 1
        
        return ml_indicators / total_indicators if total_indicators > 0 else 0.0

    def _calculate_file_hash(self, file_path: str) -> str:
        """Calculate SHA256 hash of file"""
        sha256_hash = hashlib.sha256()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha256_hash.update(chunk)
        return sha256_hash.hexdigest()

    def _is_valid_zip(self, file_path: str) -> bool:
        """Check if file is a valid ZIP/APK"""
        try:
            with zipfile.ZipFile(file_path, 'r') as zip_file:
                return True
        except:
            return False

    def _calculate_entropy(self, data: bytes) -> float:
        """Calculate Shannon entropy of data"""
        if not data:
            return 0.0
            
        # Count byte frequencies
        byte_counts = Counter(data)
        data_len = len(data)
        
        # Calculate entropy
        entropy = 0.0
        for count in byte_counts.values():
            probability = count / data_len
            if probability > 0:
                entropy -= probability * np.log2(probability)
                
        return entropy

    def save_analysis(self, output_path: str):
        """Save analysis results to JSON file"""
        with open(output_path, 'w') as f:
            json.dump(self.analysis_results, f, indent=2, default=str)

def main():
    """Example usage"""
    analyzer = AdvancedAPKAnalyzer()
    
    # Analyze an APK file
    apk_path = "YouTube.apk"  # Replace with your APK path
    if os.path.exists(apk_path):
        results = analyzer.analyze_apk(apk_path)
        
        # Print summary
        print("Advanced APK Analysis Results")
        print("=" * 50)
        print(f"File: {results['file_info']['file_name']}")
        print(f"Size: {results['file_info']['file_size']:,} bytes")
        print(f"Risk Level: {results['risk_assessment']['risk_level']}")
        print(f"Risk Score: {results['risk_assessment']['risk_score']:.2f}")
        print(f"ML Confidence: {results['risk_assessment']['ml_confidence']:.2f}")
        
        # Save detailed results
        analyzer.save_analysis(f"{apk_path}_advanced_analysis.json")
        print(f"Detailed analysis saved to {apk_path}_advanced_analysis.json")
    else:
        print(f"APK file {apk_path} not found")

if __name__ == "__main__":
    main()






