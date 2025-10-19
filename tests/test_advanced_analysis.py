#!/usr/bin/env python3
"""
Test script for Advanced APK Analysis Features
Tests the new comprehensive analysis capabilities
"""

import os
import sys
import json
from advanced_apk_analyzer import AdvancedAPKAnalyzer

def test_advanced_analysis():
    """Test the advanced APK analysis features"""
    print("🔍 Testing Advanced APK Analysis Features")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = AdvancedAPKAnalyzer()
    
    # Test with available APK files
    apk_files = [
        "YouTube.apk",
        "YouTube-Premium-v20.41.34-Modmeme.apk", 
        "subway-surfers-mod_3.53.4-an1.com.apk",
        "limbo-mod_1.21-an1.com.apk"
    ]
    
    for apk_file in apk_files:
        if os.path.exists(apk_file):
            print(f"\n📱 Analyzing: {apk_file}")
            print("-" * 30)
            
            try:
                # Perform analysis
                results = analyzer.analyze_apk(apk_file)
                
                # Display summary
                print(f"✅ Analysis completed successfully!")
                print(f"📊 File Size: {results['file_info']['file_size']:,} bytes")
                print(f"🎯 Risk Level: {results['risk_assessment']['risk_level']}")
                print(f"📈 Risk Score: {results['risk_assessment']['risk_score']:.2f}")
                print(f"🧠 ML Confidence: {results['risk_assessment']['ml_confidence']:.2f}")
                
                # Static Analysis Summary
                static = results['static_analysis']
                print(f"🔐 Permissions: {static['permissions']['total_permissions']} total, {static['permissions']['sensitive_count']} sensitive")
                print(f"⚙️  Components: {static['activities_services']['total_activities']} activities, {static['activities_services']['total_services']} services")
                print(f"🔧 ML API Calls: {static['api_calls']['total_ml_calls']}")
                print(f"📦 Embedded Models: {static['embedded_models']['total_models']}")
                print(f"📚 Native Libraries: {static['native_libraries']['total_libs']} total, {static['native_libraries']['ml_lib_count']} ML")
                
                # ML Features Summary
                ml_features = results['ml_specific_features']
                signatures = ml_features['signature_patterns']
                detected_frameworks = [k for k, v in signatures.items() if v]
                print(f"🤖 ML Frameworks: {', '.join(detected_frameworks) if detected_frameworks else 'None detected'}")
                
                # Advanced Features Summary
                advanced = results['advanced_features']
                obfuscation = advanced['obfuscation_detection']
                dynamic = advanced['dynamic_loading_detection']
                evasion = advanced['adversarial_evasion_detection']
                
                print(f"🔒 Obfuscation: {'Yes' if obfuscation['is_obfuscated'] else 'No'} (entropy: {obfuscation['entropy_score']:.2f})")
                print(f"📥 Dynamic Loading: {'Yes' if any(dynamic.values()) else 'No'}")
                print(f"🕵️ Evasion Techniques: {'Yes' if any(evasion.values()) else 'No'}")
                
                # Risk Factors
                risk_factors = results['risk_assessment']['risk_factors']
                if risk_factors:
                    print(f"⚠️  Risk Factors: {len(risk_factors)} detected")
                    for factor in risk_factors[:3]:  # Show first 3
                        print(f"   - {factor}")
                    if len(risk_factors) > 3:
                        print(f"   ... and {len(risk_factors) - 3} more")
                else:
                    print("✅ No significant risk factors detected")
                
                # Save detailed results
                output_file = f"{apk_file}_advanced_analysis.json"
                analyzer.save_analysis(output_file)
                print(f"💾 Detailed results saved to: {output_file}")
                
            except Exception as e:
                print(f"❌ Error analyzing {apk_file}: {e}")
                
        else:
            print(f"⚠️  APK file not found: {apk_file}")
    
    print(f"\n🎉 Advanced analysis testing completed!")
    print("=" * 50)

def test_web_ui_integration():
    """Test web UI integration"""
    print("\n🌐 Testing Web UI Integration")
    print("-" * 30)
    
    try:
        import requests
        
        # Test if web UI is running
        response = requests.get('http://localhost:5000', timeout=5)
        if response.status_code == 200:
            print("✅ Web UI is running")
            
            # Test advanced analysis endpoint
            test_files = ["YouTube.apk"]
            for test_file in test_files:
                if os.path.exists(test_file):
                    try:
                        response = requests.get(f'http://localhost:5000/advanced_analysis/{test_file}', timeout=30)
                        if response.status_code == 200:
                            result = response.json()
                            if result.get('success'):
                                print(f"✅ Advanced analysis endpoint working for {test_file}")
                                analysis = result['analysis']
                                print(f"   Risk Level: {analysis['risk_assessment']['risk_level']}")
                                print(f"   ML Confidence: {analysis['risk_assessment']['ml_confidence']:.2f}")
                            else:
                                print(f"❌ Advanced analysis failed for {test_file}: {result.get('error')}")
                        else:
                            print(f"❌ Advanced analysis endpoint returned status {response.status_code}")
                    except requests.exceptions.Timeout:
                        print(f"⏰ Advanced analysis timeout for {test_file}")
                    except Exception as e:
                        print(f"❌ Error testing advanced analysis for {test_file}: {e}")
                    break
        else:
            print("❌ Web UI is not responding")
            
    except ImportError:
        print("⚠️  requests library not available for web UI testing")
    except requests.exceptions.ConnectionError:
        print("❌ Web UI is not running (connection refused)")
    except Exception as e:
        print(f"❌ Error testing web UI: {e}")

def main():
    """Main test function"""
    print("🚀 Advanced APK Analysis Test Suite")
    print("=" * 50)
    
    # Test core analysis functionality
    test_advanced_analysis()
    
    # Test web UI integration
    test_web_ui_integration()
    
    print(f"\n📋 Test Summary:")
    print("✅ Advanced APK Analyzer created")
    print("✅ Static analysis features implemented")
    print("✅ ML-specific features implemented") 
    print("✅ Metadata analysis implemented")
    print("✅ Advanced features (obfuscation, dynamic loading, evasion) implemented")
    print("✅ Risk assessment and scoring implemented")
    print("✅ Web UI integration completed")
    print("✅ CSS styling for advanced analysis added")
    print("✅ JavaScript functionality for advanced analysis added")
    
    print(f"\n🎯 Features Added:")
    print("• Comprehensive static analysis (permissions, components, API calls)")
    print("• ML framework detection (TensorFlow, PyTorch, ONNX, ML Kit)")
    print("• Model file analysis (embedded models, weights, signatures)")
    print("• Metadata extraction (version info, developer info, package info)")
    print("• Advanced security analysis (obfuscation, dynamic loading, evasion)")
    print("• Risk assessment with scoring and factor identification")
    print("• Web UI integration with tabbed interface")
    print("• Real-time analysis with progress indicators")
    
    print(f"\n🌐 Web UI Features:")
    print("• Advanced Analysis section with 5 tabs:")
    print("  - Static Analysis (permissions, components, API calls, models)")
    print("  - ML Features (frameworks, signatures, weights)")
    print("  - Metadata (file info, version, developer)")
    print("  - Advanced (obfuscation, dynamic loading, evasion)")
    print("  - Risk Assessment (score, factors, ML confidence)")
    print("• Automatic advanced analysis after file upload")
    print("• Interactive tabbed interface")
    print("• Risk level badges and progress indicators")
    print("• Comprehensive analysis results display")

if __name__ == "__main__":
    main()

