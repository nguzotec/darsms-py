# SMS Service Testing & Deployment Package

Complete local testing and deployment solution for DARSMS SMS service integration.

## 📦 Package Contents

```
sms-service-project/
├── sms.py                     # Main SMS service class
├── sms_example.py             # Usage examples with multiple scenarios
├── test_local.py              # Automated local testing suite
├── LOCAL_TESTING_GUIDE.md     # Comprehensive testing documentation
├── setup.sh                   # Automated setup script (macOS/Linux)
├── setup.bat                  # Automated setup script (Windows)
└── README.md                  # This file
```

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

**macOS/Linux:**
```bash
cd /path/to/sms-service-project
chmod +x setup.sh
./setup.sh
```

**Windows:**
```bash
cd C:\path\to\sms-service-project
setup.bat
```

### Option 2: Manual Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate.bat  # Windows

# Install dependencies
pip install requests

# Run tests
python3 test_local.py

# Run examples
python3 sms_example.py
```

## 📋 File Descriptions

### sms.py
Main SMS service implementation with:
- `SMSService` class for sending SMS
- Automatic Django settings detection
- Comprehensive error handling
- Input validation
- Logging support
- Support for custom credentials override

**Key Methods:**
- `send_sms(to, message, sender_id=None)` - Send to multiple recipients
- `send_single_sms(to, message, sender_id=None)` - Send to single recipient

### sms_example.py
Demonstrates 5 different usage scenarios:
1. Sending to multiple recipients
2. Sending to single recipient
3. Using convenience function
4. Custom sender ID override
5. Error handling examples

### test_local.py
Automated test suite covering:
- Module imports
- Service initialization
- Input validation
- Headers configuration
- Method availability
- Custom credentials override

Run with: `python3 test_local.py`

### LOCAL_TESTING_GUIDE.md
Comprehensive guide including:
- Step-by-step setup instructions
- Basic functionality testing
- Advanced testing with mocks
- Unit testing framework
- Integration testing with Django
- Error handling tests
- Pre-deployment checklist
- Troubleshooting guide

### setup.sh / setup.bat
Automated setup scripts that:
- Check Python installation
- Create virtual environment
- Install dependencies
- Verify file integrity
- Check Python syntax
- Run automated tests
- Provide next steps

## 🔧 Configuration

### Before Testing:
Edit `sms.py` and update:

```python
DEFAULT_API_URL = 'https://dev.darsms.co.tz/api/v1/integrations/sms/send'
DEFAULT_API_KEY = 'your_actual_api_key'          # ← Update this
DEFAULT_SENDER_ID = 'YOUR_SENDER_ID'            # ← Update this
DEFAULT_TIMEOUT = 15
```

### For Django Projects:
Add to `settings.py`:

```python
DARSMS_API_URL = 'https://dev.darsms.co.tz/api/v1/integrations/sms/send'
DARSMS_API_KEY = 'your_actual_api_key'
DARSMS_SENDER_ID = 'YOUR_SENDER_ID'
DARSMS_TIMEOUT = 15
```

## ✅ Testing Workflow

1. **Initial Setup:**
   ```bash
   ./setup.sh  # or setup.bat on Windows
   ```

2. **Basic Validation:**
   ```bash
   python3 test_local.py
   ```

3. **Example Testing:**
   ```bash
   python3 sms_example.py
   ```

4. **Custom Tests:**
   Create test files as needed (see LOCAL_TESTING_GUIDE.md)

5. **Integration Testing:**
   Test with your Django project or main application

## 📊 Test Coverage

The `test_local.py` script tests:
- ✅ Module imports
- ✅ Service initialization
- ✅ Empty message validation
- ✅ Empty recipients validation
- ✅ Headers configuration
- ✅ Single SMS method
- ✅ Convenience function
- ✅ Custom credentials override

## 🐛 Troubleshooting

### Python not found
```bash
# Install Python 3.7+ from https://www.python.org/
# Or use package manager:
brew install python3        # macOS
apt-get install python3     # Linux
choco install python        # Windows
```

### Module import errors
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate.bat # Windows

# Reinstall requests
pip install --upgrade requests
```

### API key not working
1. Verify API key from DARSMS dashboard
2. Ensure endpoint URL is correct
3. Check network connectivity
4. Review error logs for API response

### Phone number format issues
- Use Tanzanian format: `255712345678`
- Include country code (255)
- Remove leading `+` or `0`

## 🔐 Security Notes

### Before Deployment:
- [ ] Use environment variables for credentials
- [ ] Never commit API keys to version control
- [ ] Use `.gitignore` to exclude sensitive files
- [ ] Rotate API keys regularly
- [ ] Monitor API usage for suspicious activity

### Environment Variables (Recommended):
```python
import os

DEFAULT_API_KEY = os.environ.get('DARSMS_API_KEY', 'fallback_key')
DEFAULT_SENDER_ID = os.environ.get('DARSMS_SENDER_ID', 'fallback_sender')
```

## 📈 Performance Tips

1. **Batch Sending:**
   - Send multiple messages in one request
   - DARSMS supports up to 100 numbers per request

2. **Timeout Tuning:**
   - Default 15 seconds
   - Increase for slower networks: `timeout=30`
   - Decrease for faster responses: `timeout=5`

3. **Error Handling:**
   - Implement retry logic for transient failures
   - Log failed messages for analysis
   - Use exponential backoff for retries

4. **Rate Limiting:**
   - Respect DARSMS API rate limits
   - Implement queue system for high volume

## 📝 Logging

The service logs important events:
```python
import logging
logging.getLogger('sms').setLevel(logging.DEBUG)  # Enable debug logs
```

Log levels:
- `INFO` - Message sent successfully
- `WARNING` - Phone number format warnings
- `ERROR` - Failed requests, timeout errors

## 🚢 Deployment Steps

1. **Complete all tests:**
   ```bash
   python3 test_local.py  # Should show all PASS
   ```

2. **Configure production credentials:**
   - Update API key
   - Update sender ID
   - Set environment variables if using them

3. **Test with production API:**
   - Send test messages to real numbers
   - Monitor API responses

4. **Integration testing:**
   - Test with your main application
   - Test error scenarios

5. **Deploy:**
   - Copy files to production
   - Configure DARSMS settings in production environment
   - Monitor logs for errors

## 📞 API Reference

### SMSService Class

```python
from sms import SMSService

# Initialize
service = SMSService()

# Or with custom settings
service = SMSService(
    api_url='custom_url',
    api_key='custom_key',
    sender_id='CUSTOMID',
    timeout=20
)

# Send SMS
response = service.send_sms(
    to=['255712345678', '255741801144'],
    message='Your message here',
    sender_id='OVERRIDE'  # Optional
)

# Send single SMS
response = service.send_single_sms(
    to='255712345678',
    message='Single message',
    sender_id='OVERRIDE'  # Optional
)
```

### Response Format

Success response:
```python
{
    "status": "success",
    "message_id": "123456",
    "sent": 2,
    "failed": 0
}
```

## 📚 Additional Resources

- [DARSMS Official Documentation](https://darsms.co.tz/)
- [Requests Library Docs](https://requests.readthedocs.io/)
- [Python logging module](https://docs.python.org/3/library/logging.html)
- [Django SMS integration patterns](https://www.djangoproject.com/)

## 💡 Best Practices

1. **Always validate input** before sending
2. **Use try-except blocks** for error handling
3. **Log all API interactions** for debugging
4. **Implement retry logic** for robustness
5. **Monitor API usage** regularly
6. **Update credentials securely** (use env vars)
7. **Test with mock API** before going live
8. **Have a fallback mechanism** for failed messages

## 📞 Support

For issues or questions:
1. Check LOCAL_TESTING_GUIDE.md troubleshooting section
2. Review error logs for detailed error messages
3. Verify API credentials and endpoint
4. Test with `test_local.py` to isolate issues
5. Contact DARSMS support with API response errors

## 📄 License

Use according to your project's license agreement.

---

**Version:** 1.0  
**Last Updated:** May 9, 2026  
**Status:** Ready for Production
