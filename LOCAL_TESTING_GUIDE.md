# Local Testing Guide for SMS Service

This guide provides step-by-step instructions to test the SMS service locally before deploying it to your production project.

## Prerequisites

- Python 3.7 or higher installed
- `pip` package manager
- Git (optional, for version control)
- Terminal/Command prompt access

## Step 1: Project Setup

### 1.1 Create a project directory
```bash
mkdir sms-service-project
cd sms-service-project
```

### 1.2 Copy the files
Copy these files into your project directory:
- `sms.py` - Main SMS service
- `sms_example.py` - Example usage
- `LOCAL_TESTING_GUIDE.md` - This file

```bash
# Your directory structure should look like:
sms-service-project/
├── sms.py
├── sms_example.py
└── LOCAL_TESTING_GUIDE.md
```

## Step 2: Install Dependencies

### 2.1 Create a virtual environment (recommended)
```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 2.2 Install required packages
```bash
pip install requests
```

### 2.3 Verify installation
```bash
pip list
```

You should see `requests` in the output.

## Step 3: Configuration

### 3.1 Update API credentials
Edit `sms.py` and update these constants with your actual DARSMS credentials:

```python
DEFAULT_API_URL = 'https://dev.darsms.co.tz/api/v1/integrations/sms/send'
DEFAULT_API_KEY = 'your_actual_api_key_here'
DEFAULT_SENDER_ID = 'YOUR_SENDER_ID'
DEFAULT_TIMEOUT = 15
```

### 3.2 For Django projects
If using with Django, add to your `settings.py`:

```python
# settings.py
DARSMS_API_URL = 'https://dev.darsms.co.tz/api/v1/integrations/sms/send'
DARSMS_API_KEY = 'your_actual_api_key_here'
DARSMS_SENDER_ID = 'YOUR_SENDER_ID'
DARSMS_TIMEOUT = 15
```

## Step 4: Basic Testing

### 4.1 Test import
```bash
python3 -c "from sms import SMSService, send_sms; print('✅ Import successful')"
```

### 4.2 Test basic functionality
Create a test file `test_basic.py`:

```python
from sms import SMSService

# Initialize service
sms_service = SMSService()

# Test 1: Check service initialization
print("✅ Service initialized successfully")
print(f"   API URL: {sms_service.api_url}")
print(f"   Sender ID: {sms_service.sender_id}")
print(f"   Timeout: {sms_service.timeout}s")

# Test 2: Validate input (won't send, just checks validation)
try:
    # This should raise ValueError for empty message
    sms_service.send_sms(to=["255712345678"], message="")
except ValueError as e:
    print(f"✅ Validation working: {e}")
```

Run it:
```bash
python3 test_basic.py
```

## Step 5: Testing with Examples

### 5.1 Run the example file (dry run)
Edit `sms_example.py` and comment out the actual sending for a dry run:

```python
# Comment out the actual send, just print what would be sent
# response = sms_service.send_sms(to=recipients, message=message)
print(f"Would send to: {recipients}")
print(f"Message: {message}")
```

### 5.2 Run with real test numbers (if credentials are valid)
```bash
python3 sms_example.py
```

## Step 6: Advanced Testing

### 6.1 Create a test with mock responses
Create `test_with_mock.py`:

```python
from unittest.mock import patch, MagicMock
from sms import SMSService

# Mock the requests.post method
with patch('requests.post') as mock_post:
    # Setup mock response
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "status": "success",
        "message_id": "123456",
        "sent": 2
    }
    mock_post.return_value = mock_response

    # Test
    sms_service = SMSService()
    result = sms_service.send_sms(
        to=["255712345678"],
        message="Test message"
    )
    
    print(f"✅ Mock test passed")
    print(f"   Result: {result}")
    print(f"   Called: {mock_post.called}")
```

Run it:
```bash
python3 test_with_mock.py
```

### 6.2 Create a comprehensive test suite
Create `test_sms_service.py`:

```python
import unittest
from sms import SMSService
import requests

class TestSMSService(unittest.TestCase):
    
    def setUp(self):
        self.sms_service = SMSService()
    
    def test_service_initialization(self):
        """Test service initializes correctly"""
        self.assertIsNotNone(self.sms_service.api_url)
        self.assertIsNotNone(self.sms_service.api_key)
        self.assertEqual(self.sms_service.sender_id, 'DARSMS')
    
    def test_empty_message_validation(self):
        """Test that empty messages raise ValueError"""
        with self.assertRaises(ValueError):
            self.sms_service.send_sms(to=["255712345678"], message="")
    
    def test_empty_recipients_validation(self):
        """Test that empty recipient list raises ValueError"""
        with self.assertRaises(ValueError):
            self.sms_service.send_sms(to=[], message="Test")
    
    def test_headers_setup(self):
        """Test that headers are properly configured"""
        self.assertEqual(self.sms_service.headers["Content-Type"], "application/json")
        self.assertIn("X-API-Key", self.sms_service.headers)

if __name__ == '__main__':
    unittest.main()
```

Run tests:
```bash
python3 -m unittest test_sms_service.py -v
```

## Step 7: Integration Testing

### 7.1 Test with Django (if applicable)
Create `test_django_integration.py`:

```python
import os
import django

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'your_project.settings')
django.setup()

from sms import SMSService

# Now test with Django settings
sms_service = SMSService()
print("✅ Django integration successful")
print(f"   Using settings from Django config")
```

### 7.2 Test error handling
Create `test_error_handling.py`:

```python
from sms import SMSService
import requests

sms_service = SMSService()

# Test 1: Invalid phone number format (warning)
print("Test 1: Invalid phone number format")
try:
    # This should log a warning but still attempt to send
    result = sms_service.send_sms(
        to=["invalid_number"],
        message="Test"
    )
except Exception as e:
    print(f"✅ Error handled: {type(e).__name__}")

# Test 2: Network timeout simulation
print("\nTest 2: Timeout handling")
try:
    sms_service_short_timeout = SMSService(timeout=0.001)
    result = sms_service_short_timeout.send_sms(
        to=["255712345678"],
        message="Test"
    )
except requests.Timeout:
    print("✅ Timeout handled correctly")
except Exception as e:
    print(f"✅ Error handled: {type(e).__name__}")
```

## Step 8: Pre-Deployment Checklist

- [ ] All dependencies installed (`pip list` shows `requests`)
- [ ] API credentials configured correctly in `sms.py` or Django settings
- [ ] Basic import test passes
- [ ] Validation tests pass
- [ ] Example script runs without syntax errors
- [ ] Mock tests pass
- [ ] Unit tests pass (`unittest`)
- [ ] Error handling tested
- [ ] Logging configured properly
- [ ] Phone number formats validated
- [ ] API response parsing works
- [ ] Timeout handling works
- [ ] Code follows PEP 8 standards

## Step 9: Code Quality Checks

### 9.1 Check code syntax
```bash
python3 -m py_compile sms.py sms_example.py
```

### 9.2 Check code style (optional, requires flake8)
```bash
pip install flake8
flake8 sms.py
```

### 9.3 Check for common issues (optional, requires pylint)
```bash
pip install pylint
pylint sms.py
```

## Step 10: Deployment Preparation

### 10.1 Production API credentials
- Update `DEFAULT_API_KEY` with production credentials
- Update `DEFAULT_API_URL` if using production endpoint
- Keep sensitive credentials in environment variables:

```python
import os
DEFAULT_API_KEY = os.environ.get('DARSMS_API_KEY', 'fallback_key')
```

### 10.2 Logging configuration
Update logging level for production:
```python
logging.basicConfig(level=logging.WARNING)  # Less verbose in production
```

### 10.3 Performance considerations
- Consider rate limiting for bulk SMS
- Implement retry logic for failed messages
- Monitor API response times

## Troubleshooting

### Issue: Module not found
```bash
# Solution: Ensure sms.py is in the same directory
# or add to Python path
export PYTHONPATH="${PYTHONPATH}:/path/to/sms-service-project"
```

### Issue: API key not working
- Verify API key is correct
- Check API endpoint is accessible
- Ensure phone numbers are in correct format (Tanzanian: 255XXXXXXXXX)

### Issue: Timeout errors
- Increase `DARSMS_TIMEOUT` value
- Check network connectivity
- Verify API endpoint is responding

### Issue: Invalid phone number
- Format: Use Tanzanian numbers like `255712345678`
- Include country code (255 for Tanzania)
- Remove leading `+` or `0`

## Additional Resources

- DARSMS API Documentation: Check their official docs for latest API specs
- Requests Library: https://requests.readthedocs.io/
- Python SMS Best Practices: https://www.twilio.com/

## Contact & Support

For issues or questions:
1. Check logs for error messages
2. Verify API credentials
3. Test with mock responses first
4. Review error handling in sms.py
