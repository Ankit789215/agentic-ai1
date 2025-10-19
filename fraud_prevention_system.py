#!/usr/bin/env python3
"""
Comprehensive Fraud Prevention and Security System for APK Detection
Protects against malicious files, fake uploads, and system abuse
"""

import os
import hashlib
try:
    import magic
    MAGIC_AVAILABLE = True
except ImportError:
    MAGIC_AVAILABLE = False
    print("Warning: python-magic not available. File type validation will be limited.")
import zipfile
import tempfile
import shutil
import time
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import numpy as np
from datetime import datetime, timedelta
import re

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class FraudPreventionSystem:
    """Advanced fraud prevention and security system"""
    
    def __init__(self):
        self.suspicious_patterns = {
            'file_extensions': ['.exe', '.bat', '.cmd', '.scr', '.pif', '.com', '.vbs', '.js'],
            'malicious_names': ['virus', 'trojan', 'malware', 'backdoor', 'keylogger', 'rootkit'],
            'suspicious_strings': ['eval(', 'exec(', 'system(', 'shell_exec', 'base64_decode'],
            'fake_apk_indicators': ['not_an_apk', 'fake_file', 'test_file', 'dummy']
        }
        
        self.rate_limits = {
            'uploads_per_hour': 10,
            'uploads_per_day': 50,
            'max_file_size': 500 * 1024 * 1024,  # 500MB
            'min_file_size': 1024,  # 1KB
        }
        
        self.user_sessions = {}
        self.blocked_ips = set()
        self.suspicious_files = set()
        
        # Load existing blacklists
        self.load_blacklists()

    def validate_upload(self, file_path: str, file_size: int, user_ip: str, user_agent: str) -> Dict[str, Any]:
        """Comprehensive upload validation"""
        validation_result = {
            'is_valid': True,
            'risk_level': 'LOW',
            'warnings': [],
            'errors': [],
            'security_flags': []
        }
        
        try:
            # 1. Rate limiting check
            rate_check = self.check_rate_limits(user_ip)
            if not rate_check['allowed']:
                validation_result['is_valid'] = False
                validation_result['errors'].append(f"Rate limit exceeded: {rate_check['reason']}")
                return validation_result
            
            # 2. File size validation
            size_check = self.validate_file_size(file_size)
            if not size_check['valid']:
                validation_result['is_valid'] = False
                validation_result['errors'].append(size_check['reason'])
                return validation_result
            
            # 3. File type validation
            type_check = self.validate_file_type(file_path)
            if not type_check['valid']:
                validation_result['is_valid'] = False
                validation_result['errors'].append(type_check['reason'])
                return validation_result
            
            # 4. Malware detection
            malware_check = self.detect_malware(file_path)
            if malware_check['detected']:
                validation_result['is_valid'] = False
                validation_result['risk_level'] = 'CRITICAL'
                validation_result['errors'].append(f"Malware detected: {malware_check['reason']}")
                self.block_ip(user_ip, "Malware upload attempt")
                return validation_result
            
            # 5. APK structure validation
            apk_check = self.validate_apk_structure(file_path)
            if not apk_check['valid']:
                validation_result['is_valid'] = False
                validation_result['errors'].append(apk_check['reason'])
                return validation_result
            
            # 6. Suspicious content analysis
            content_check = self.analyze_suspicious_content(file_path)
            if content_check['suspicious']:
                validation_result['risk_level'] = 'HIGH'
                validation_result['warnings'].extend(content_check['warnings'])
                validation_result['security_flags'].extend(content_check['flags'])
            
            # 7. Hash-based reputation check
            hash_check = self.check_file_reputation(file_path)
            if hash_check['reputation'] == 'MALICIOUS':
                validation_result['is_valid'] = False
                validation_result['risk_level'] = 'CRITICAL'
                validation_result['errors'].append("File is known to be malicious")
                return validation_result
            elif hash_check['reputation'] == 'SUSPICIOUS':
                validation_result['risk_level'] = 'HIGH'
                validation_result['warnings'].append("File has suspicious reputation")
            
            # 8. User behavior analysis
            behavior_check = self.analyze_user_behavior(user_ip, user_agent)
            if behavior_check['suspicious']:
                validation_result['risk_level'] = 'MEDIUM'
                validation_result['warnings'].extend(behavior_check['warnings'])
            
            # Update user session
            self.update_user_session(user_ip, file_path, validation_result)
            
            return validation_result
            
        except Exception as e:
            logger.error(f"Validation error: {e}")
            validation_result['is_valid'] = False
            validation_result['errors'].append("Validation failed due to system error")
            return validation_result

    def check_rate_limits(self, user_ip: str) -> Dict[str, Any]:
        """Check if user has exceeded rate limits"""
        current_time = time.time()
        
        if user_ip not in self.user_sessions:
            self.user_sessions[user_ip] = {
                'uploads': [],
                'last_upload': 0,
                'total_uploads': 0
            }
        
        session = self.user_sessions[user_ip]
        
        # Clean old uploads (older than 24 hours)
        session['uploads'] = [t for t in session['uploads'] if current_time - t < 86400]
        
        # Check hourly limit
        hourly_uploads = [t for t in session['uploads'] if current_time - t < 3600]
        if len(hourly_uploads) >= self.rate_limits['uploads_per_hour']:
            return {
                'allowed': False,
                'reason': f"Hourly limit exceeded ({self.rate_limits['uploads_per_hour']} uploads/hour)"
            }
        
        # Check daily limit
        if len(session['uploads']) >= self.rate_limits['uploads_per_day']:
            return {
                'allowed': False,
                'reason': f"Daily limit exceeded ({self.rate_limits['uploads_per_day']} uploads/day)"
            }
        
        return {'allowed': True}

    def validate_file_size(self, file_size: int) -> Dict[str, Any]:
        """Validate file size"""
        if file_size > self.rate_limits['max_file_size']:
            return {
                'valid': False,
                'reason': f"File too large ({file_size / 1024 / 1024:.1f}MB > {self.rate_limits['max_file_size'] / 1024 / 1024}MB)"
            }
        
        if file_size < self.rate_limits['min_file_size']:
            return {
                'valid': False,
                'reason': f"File too small ({file_size} bytes < {self.rate_limits['min_file_size']} bytes)"
            }
        
        return {'valid': True}

    def validate_file_type(self, file_path: str) -> Dict[str, Any]:
        """Validate file type using magic numbers"""
        try:
            # Check file extension
            if not file_path.lower().endswith('.apk'):
                return {
                    'valid': False,
                    'reason': "File must have .apk extension"
                }
            
            # Check MIME type
            if MAGIC_AVAILABLE:
                try:
                    mime_type = magic.from_file(file_path, mime=True)
                    if mime_type != 'application/vnd.android.package-archive':
                        return {
                            'valid': False,
                            'reason': f"Invalid file type: {mime_type}"
                        }
                except:
                    pass  # Fall through to ZIP validation
            
            # Fallback: check if it's a valid ZIP file (APK is a ZIP)
            try:
                with zipfile.ZipFile(file_path, 'r') as zip_file:
                    zip_file.testzip()
            except:
                return {
                    'valid': False,
                    'reason': "File is not a valid APK/ZIP archive"
                }
            
            return {'valid': True}
            
        except Exception as e:
            return {
                'valid': False,
                'reason': f"File type validation failed: {str(e)}"
            }

    def detect_malware(self, file_path: str) -> Dict[str, Any]:
        """Detect potential malware in the file"""
        try:
            # Check for suspicious file names
            filename = os.path.basename(file_path).lower()
            for pattern in self.suspicious_patterns['malicious_names']:
                if pattern in filename:
                    return {
                        'detected': True,
                        'reason': f"Suspicious filename contains '{pattern}'"
                    }
            
            # Check for fake APK indicators
            for indicator in self.suspicious_patterns['fake_apk_indicators']:
                if indicator in filename:
                    return {
                        'detected': True,
                        'reason': f"Fake APK indicator: '{indicator}'"
                    }
            
            # Check file content for suspicious patterns
            try:
                with open(file_path, 'rb') as f:
                    content = f.read(1024 * 1024)  # Read first 1MB
                    
                    # Check for suspicious strings
                    for pattern in self.suspicious_patterns['suspicious_strings']:
                        if pattern.encode() in content:
                            return {
                                'detected': True,
                                'reason': f"Suspicious content pattern: '{pattern}'"
                            }
                    
                    # Check for executable signatures
                    if content.startswith(b'MZ') or content.startswith(b'\x7fELF'):
                        return {
                            'detected': True,
                            'reason': "File contains executable signatures"
                        }
                        
            except Exception as e:
                logger.warning(f"Content analysis failed: {e}")
            
            return {'detected': False}
            
        except Exception as e:
            logger.error(f"Malware detection error: {e}")
            return {'detected': False}

    def validate_apk_structure(self, file_path: str) -> Dict[str, Any]:
        """Validate APK structure and required files"""
        try:
            with zipfile.ZipFile(file_path, 'r') as apk:
                files = apk.namelist()
                
                # Check for required APK files
                required_files = ['AndroidManifest.xml', 'classes.dex']
                missing_files = [f for f in required_files if f not in files]
                
                if missing_files:
                    return {
                        'valid': False,
                        'reason': f"Missing required APK files: {', '.join(missing_files)}"
                    }
                
                # Check for suspicious files
                suspicious_files = [f for f in files if any(ext in f.lower() for ext in self.suspicious_patterns['file_extensions'])]
                if suspicious_files:
                    return {
                        'valid': False,
                        'reason': f"Suspicious files found: {', '.join(suspicious_files[:5])}"
                    }
                
                # Check for unusually large files
                for file_info in apk.filelist:
                    if file_info.file_size > 100 * 1024 * 1024:  # 100MB
                        return {
                            'valid': False,
                            'reason': f"Unusually large file: {file_info.filename} ({file_info.file_size / 1024 / 1024:.1f}MB)"
                        }
                
                return {'valid': True}
                
        except Exception as e:
            return {
                'valid': False,
                'reason': f"APK structure validation failed: {str(e)}"
            }

    def analyze_suspicious_content(self, file_path: str) -> Dict[str, Any]:
        """Analyze file content for suspicious patterns"""
        result = {
            'suspicious': False,
            'warnings': [],
            'flags': []
        }
        
        try:
            with zipfile.ZipFile(file_path, 'r') as apk:
                # Check for obfuscated code
                dex_files = [f for f in apk.namelist() if f.endswith('.dex')]
                if len(dex_files) > 10:
                    result['suspicious'] = True
                    result['warnings'].append("High number of DEX files (possible obfuscation)")
                    result['flags'].append('OBFUSCATION')
                
                # Check for native libraries
                native_libs = [f for f in apk.namelist() if f.startswith('lib/') and f.endswith('.so')]
                if len(native_libs) > 20:
                    result['suspicious'] = True
                    result['warnings'].append("High number of native libraries")
                    result['flags'].append('NATIVE_LIBS')
                
                # Check for encrypted/compressed resources
                encrypted_files = [f for f in apk.namelist() if f.endswith('.enc') or f.endswith('.crypt')]
                if encrypted_files:
                    result['suspicious'] = True
                    result['warnings'].append("Encrypted files detected")
                    result['flags'].append('ENCRYPTION')
                
                # Check for dynamic loading indicators
                try:
                    manifest_data = apk.read('AndroidManifest.xml')
                    manifest_text = manifest_data.decode('utf-8', errors='ignore')
                    
                    if 'DexClassLoader' in manifest_text or 'PathClassLoader' in manifest_text:
                        result['suspicious'] = True
                        result['warnings'].append("Dynamic loading capabilities detected")
                        result['flags'].append('DYNAMIC_LOADING')
                        
                except Exception as e:
                    logger.warning(f"Manifest analysis failed: {e}")
                
        except Exception as e:
            logger.error(f"Content analysis error: {e}")
        
        return result

    def check_file_reputation(self, file_path: str) -> Dict[str, Any]:
        """Check file reputation using hash"""
        try:
            # Calculate file hash
            file_hash = self.calculate_file_hash(file_path)
            
            # Check against known malicious hashes
            if file_hash in self.suspicious_files:
                return {'reputation': 'MALICIOUS'}
            
            # Check against known good hashes (if we had a database)
            # For now, we'll use a simple heuristic
            
            return {'reputation': 'UNKNOWN'}
            
        except Exception as e:
            logger.error(f"Reputation check error: {e}")
            return {'reputation': 'UNKNOWN'}

    def analyze_user_behavior(self, user_ip: str, user_agent: str) -> Dict[str, Any]:
        """Analyze user behavior for suspicious patterns"""
        result = {
            'suspicious': False,
            'warnings': []
        }
        
        # Check for suspicious user agents
        suspicious_agents = ['bot', 'crawler', 'spider', 'scraper', 'wget', 'curl']
        if any(agent in user_agent.lower() for agent in suspicious_agents):
            result['suspicious'] = True
            result['warnings'].append("Suspicious user agent detected")
        
        # Check for rapid successive uploads
        if user_ip in self.user_sessions:
            session = self.user_sessions[user_ip]
            if len(session['uploads']) > 5:
                time_diff = time.time() - session['uploads'][-1]
                if time_diff < 60:  # Less than 1 minute between uploads
                    result['suspicious'] = True
                    result['warnings'].append("Rapid successive uploads detected")
        
        return result

    def calculate_file_hash(self, file_path: str) -> str:
        """Calculate SHA256 hash of file"""
        sha256_hash = hashlib.sha256()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha256_hash.update(chunk)
        return sha256_hash.hexdigest()

    def update_user_session(self, user_ip: str, file_path: str, validation_result: Dict[str, Any]):
        """Update user session with upload information"""
        current_time = time.time()
        
        if user_ip not in self.user_sessions:
            self.user_sessions[user_ip] = {
                'uploads': [],
                'last_upload': 0,
                'total_uploads': 0,
                'risk_history': []
            }
        
        session = self.user_sessions[user_ip]
        session['uploads'].append(current_time)
        session['last_upload'] = current_time
        session['total_uploads'] += 1
        session['risk_history'].append({
            'timestamp': current_time,
            'risk_level': validation_result['risk_level'],
            'file_hash': self.calculate_file_hash(file_path)
        })
        
        # Keep only last 100 risk history entries
        if len(session['risk_history']) > 100:
            session['risk_history'] = session['risk_history'][-100:]

    def block_ip(self, user_ip: str, reason: str):
        """Block an IP address"""
        self.blocked_ips.add(user_ip)
        logger.warning(f"Blocked IP {user_ip}: {reason}")

    def is_ip_blocked(self, user_ip: str) -> bool:
        """Check if IP is blocked"""
        return user_ip in self.blocked_ips

    def load_blacklists(self):
        """Load existing blacklists from files"""
        try:
            # Load blocked IPs
            blocked_ips_file = Path("security/blocked_ips.json")
            if blocked_ips_file.exists():
                with open(blocked_ips_file, 'r') as f:
                    blocked_data = json.load(f)
                    self.blocked_ips = set(blocked_data.get('ips', []))
            
            # Load suspicious file hashes
            suspicious_files_file = Path("security/suspicious_files.json")
            if suspicious_files_file.exists():
                with open(suspicious_files_file, 'r') as f:
                    suspicious_data = json.load(f)
                    self.suspicious_files = set(suspicious_data.get('hashes', []))
                    
        except Exception as e:
            logger.error(f"Failed to load blacklists: {e}")

    def save_blacklists(self):
        """Save blacklists to files"""
        try:
            # Create security directory
            security_dir = Path("security")
            security_dir.mkdir(exist_ok=True)
            
            # Save blocked IPs
            with open(security_dir / "blocked_ips.json", 'w') as f:
                json.dump({'ips': list(self.blocked_ips)}, f, indent=2)
            
            # Save suspicious file hashes
            with open(security_dir / "suspicious_files.json", 'w') as f:
                json.dump({'hashes': list(self.suspicious_files)}, f, indent=2)
                
        except Exception as e:
            logger.error(f"Failed to save blacklists: {e}")

    def get_security_report(self) -> Dict[str, Any]:
        """Generate security report"""
        return {
            'blocked_ips': len(self.blocked_ips),
            'suspicious_files': len(self.suspicious_files),
            'active_sessions': len(self.user_sessions),
            'total_uploads_today': sum(
                len([t for t in session['uploads'] if time.time() - t < 86400])
                for session in self.user_sessions.values()
            ),
            'high_risk_uploads': sum(
                len([h for h in session['risk_history'] if h['risk_level'] in ['HIGH', 'CRITICAL']])
                for session in self.user_sessions.values()
            )
        }

# Global instance
fraud_prevention = FraudPreventionSystem()

def validate_upload_security(file_path: str, file_size: int, user_ip: str, user_agent: str) -> Dict[str, Any]:
    """Main function to validate upload security"""
    return fraud_prevention.validate_upload(file_path, file_size, user_ip, user_agent)

def get_security_report() -> Dict[str, Any]:
    """Get security report"""
    return fraud_prevention.get_security_report()

def is_ip_blocked(user_ip: str) -> bool:
    """Check if IP is blocked"""
    return fraud_prevention.is_ip_blocked(user_ip)
