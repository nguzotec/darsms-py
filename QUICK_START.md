# 🚀 Quick Start Guide

Get the SMS service running in 5 minutes!

## Step 1: Copy Files (30 seconds)

Ensure you have these files in one folder:
- `sms.py` - Main service
- `sms_example.py` - Examples
- `test_local.py` - Tests
- `requirements.txt` - Dependencies

## Step 2: Install Dependencies (1 minute)

```bash
# Option A: Using pip (fastest)
pip install -r requirements.txt

# Option B: Using python3 -m pip
python3 -m pip install requests

# Option C: Using setup script (automated)
./setup.sh                    # macOS/Linux
# or
setup.bat                     # Windows
```

## Step 3: Configure Credentials (1 minute)

Edit `sms.py` and update your API credentials:

```python
DEFAULT_API_KEY = "your_darsms_api_key_here"
DEFAULT_SENDER_ID = "YOUR_SENDER_ID"
```

## Step 4: Run Tests (1 minute)

```bash
python3 test_local.py
```

Expected output:
```
🎉 All tests passed! Service is ready for deployment.
```

## Step 5: Test with Real Example (2 minutes)

Update phone numbers in `sms_example.py`:
```python
recipients = ["255712345678", "255741801144"]  # Your test numbers
message = "Test message from SMS service"
```

Run the example:
```bash
python3 sms_example.py
```

---

## 📝 Basic Usage

### Send SMS (Single Recipient)
```python
from sms import SMSService

service = SMSService()
response = service.send_single_sms(
    to="255712345678",
    message="Hello World!"
)
print(response)
```

### Send SMS (Multiple Recipients)
```python
from sms import SMSService

service = SMSService()
response = service.send_sms(
    to=["255712345678", "255741801144"],
    message="Hello World!"
)
print(response)
```

### Quick Function
```python
from sms import send_sms

response = send_sms(
    to=["255712345678"],
    message="Quick message!"
)
print(response)
```

---

## 🔥 Common Issues

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: requests` | Run `pip install requests` |
| `API key error` | Check `DEFAULT_API_KEY` in sms.py |
| `Network timeout` | Increase `DARSMS_TIMEOUT` value |
| `Invalid phone` | Use format: `255712345678` (no + or 0) |
| `Syntax error` | Run `python3 -m py_compile sms.py` |

---

## ✅ Checklist for Deployment

- [ ] All tests pass (`python3 test_local.py` shows 8/8)
- [ ] API credentials configured
- [ ] Test messages sent successfully
- [ ] Phone numbers validated
- [ ] Error handling tested
- [ ] Integration with your app tested
- [ ] Logging configured
- [ ] Environment variables set (if needed)

---

## 📚 Next Steps

For more detailed information, see:
- `README.md` - Full package documentation
- `LOCAL_TESTING_GUIDE.md` - Advanced testing scenarios
- `sms_example.py` - Real usage examples

---

## 🆘 Getting Help

1. Check the error message
2. Review `LOCAL_TESTING_GUIDE.md` troubleshooting section
3. Run `python3 test_local.py` to diagnose
4. Review logs in service output

---

**That's it! You're ready to go.** 🎉
