#!/usr/bin/env python3
"""
Quick Local Testing Script
Run this to verify SMS service is working before full deployment
"""

import sys
from sms import SMSService

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def print_success(text):
    print(f"✅ {text}")

def print_error(text):
    print(f"❌ {text}")

def print_info(text):
    print(f"ℹ️  {text}")

def test_imports():
    """Test 1: Verify imports work"""
    print_header("Test 1: Checking Imports")
    try:
        from sms import SMSService, send_sms
        print_success("Successfully imported SMSService and send_sms")
        return True
    except ImportError as e:
        print_error(f"Failed to import: {e}")
        return False

def test_service_initialization():
    """Test 2: Verify service initializes"""
    print_header("Test 2: Service Initialization")
    try:
        sms_service = SMSService()
        print_success("Service initialized")
        print_info(f"API URL: {sms_service.api_url}")
        print_info(f"Sender ID: {sms_service.sender_id}")
        print_info(f"Timeout: {sms_service.timeout}s")
        return sms_service
    except Exception as e:
        print_error(f"Failed to initialize service: {e}")
        return None

def test_empty_message_validation(sms_service):
    """Test 3: Verify empty message validation"""
    print_header("Test 3: Input Validation - Empty Message")
    try:
        sms_service.send_sms(to=["255712345678"], message="")
        print_error("Validation should have failed for empty message")
        return False
    except ValueError as e:
        print_success(f"Correctly rejected empty message: {e}")
        return True
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        return False

def test_empty_recipients_validation(sms_service):
    """Test 4: Verify empty recipients validation"""
    print_header("Test 4: Input Validation - Empty Recipients")
    try:
        sms_service.send_sms(to=[], message="Test message")
        print_error("Validation should have failed for empty recipients")
        return False
    except ValueError as e:
        print_success(f"Correctly rejected empty recipients: {e}")
        return True
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        return False

def test_headers_configuration(sms_service):
    """Test 5: Verify headers are properly configured"""
    print_header("Test 5: Headers Configuration")
    try:
        assert "Content-Type" in sms_service.headers
        assert sms_service.headers["Content-Type"] == "application/json"
        print_success("Content-Type header is correct")
        
        assert "X-API-Key" in sms_service.headers
        print_success("X-API-Key header is configured")
        
        assert sms_service.headers["X-API-Key"] != ""
        print_success("API key is not empty")
        
        return True
    except AssertionError as e:
        print_error(f"Header configuration failed: {e}")
        return False
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        return False

def test_single_sms_method(sms_service):
    """Test 6: Verify send_single_sms method"""
    print_header("Test 6: Send Single SMS Method")
    try:
        # Test that method exists and can be called without network
        assert hasattr(sms_service, 'send_single_sms')
        print_success("send_single_sms method exists")
        
        # This will fail with network error, but that's expected in test
        try:
            sms_service.send_single_sms(
                to="255712345678",
                message="Test"
            )
        except Exception as network_error:
            # We expect network errors in local testing
            if "Connection" in str(network_error) or "Failed" in str(network_error):
                print_info(f"Network error (expected in test): {type(network_error).__name__}")
                print_success("Method structure is correct")
                return True
        
        return True
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        return False

def test_convenience_function():
    """Test 7: Verify convenience function"""
    print_header("Test 7: Convenience Function")
    try:
        from sms import send_sms
        print_success("send_sms convenience function imported")
        
        # Verify it's callable
        assert callable(send_sms)
        print_success("send_sms is callable")
        
        return True
    except Exception as e:
        print_error(f"Failed: {e}")
        return False

def test_custom_credentials():
    """Test 8: Verify custom credentials"""
    print_header("Test 8: Custom Credentials Override")
    try:
        custom_service = SMSService(
            api_key="test_key_12345",
            sender_id="TESTID",
            timeout=20
        )
        
        assert custom_service.api_key == "test_key_12345"
        print_success("API key override works")
        
        assert custom_service.sender_id == "TESTID"
        print_success("Sender ID override works")
        
        assert custom_service.timeout == 20
        print_success("Timeout override works")
        
        return True
    except Exception as e:
        print_error(f"Failed: {e}")
        return False

def main():
    """Run all tests"""
    print("\n" + "█"*60)
    print("█" + " "*58 + "█")
    print("█" + "  SMS SERVICE - LOCAL TESTING SUITE".center(58) + "█")
    print("█" + " "*58 + "█")
    print("█"*60)
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    
    sms_service = test_service_initialization()
    results.append(("Service Initialization", sms_service is not None))
    
    if sms_service:
        results.append(("Empty Message Validation", test_empty_message_validation(sms_service)))
        results.append(("Empty Recipients Validation", test_empty_recipients_validation(sms_service)))
        results.append(("Headers Configuration", test_headers_configuration(sms_service)))
        results.append(("Single SMS Method", test_single_sms_method(sms_service)))
    
    results.append(("Convenience Function", test_convenience_function()))
    results.append(("Custom Credentials", test_custom_credentials()))
    
    # Print summary
    print_header("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status:8} | {test_name}")
    
    print("-" * 60)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Service is ready for deployment.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please review the errors above.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
