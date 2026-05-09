
import requests
import json
import logging
from typing import List, Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Default settings (can be overridden in settings.py)
DEFAULT_API_URL = 'https://dev.darsms.co.tz/api/v1/integrations/sms/send'
DEFAULT_API_KEY = 'darsms_a50ce01beec2823746d25e15694076c4dc478ed8fa4019ce'
DEFAULT_SENDER_ID = 'MZENGA SEC'
DEFAULT_TIMEOUT = 15

class SMSService:
    def __init__(self, api_url: Optional[str] = None, api_key: Optional[str] = None,
                 sender_id: Optional[str] = None, timeout: Optional[int] = None):
        # Try to import settings if available (for Django projects)
        try:
            from django.conf import settings as django_settings
            self.api_url = getattr(django_settings, 'DARSMS_API_URL', DEFAULT_API_URL)
            self.api_key = getattr(django_settings, 'DARSMS_API_KEY', DEFAULT_API_KEY)
            self.sender_id = getattr(django_settings, 'DARSMS_SENDER_ID', DEFAULT_SENDER_ID)
            self.timeout = getattr(django_settings, 'DARSMS_TIMEOUT', DEFAULT_TIMEOUT)
        except ImportError:
            # Fallback to defaults or provided parameters
            self.api_url = api_url or DEFAULT_API_URL
            self.api_key = api_key or DEFAULT_API_KEY
            self.sender_id = sender_id or DEFAULT_SENDER_ID
            self.timeout = timeout or DEFAULT_TIMEOUT

        self.headers = {
            "Content-Type": "application/json",
            "X-API-Key": self.api_key,
        }

    def send_sms(self, to: List[str], message: str, sender_id: Optional[str] = None) -> dict:
        """
        Send SMS to multiple recipients.

        Args:
            to: List of phone numbers (e.g., ['255712345678', '255754321987'])
            message: The SMS message content
            sender_id: Optional sender ID override

        Returns:
            dict: Response from the API

        Raises:
            requests.RequestException: For network-related errors
            ValueError: For invalid input
        """
        if not to:
            raise ValueError("Recipient list cannot be empty")

        if not message or not message.strip():
            raise ValueError("Message cannot be empty")

        # Validate phone numbers (basic check)
        for phone in to:
            if not phone.startswith('+') and not phone.startswith('255'):
                logger.warning(f"Phone number {phone} may not be in correct format")

        payload = {
            "senderId": sender_id or self.sender_id,
            "to": to,
            "message": message.strip()
        }

        try:
            logger.info(f"Sending SMS to {len(to)} recipients")
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=self.timeout
            )

            response.raise_for_status()  # Raise exception for bad status codes

            result = response.json()
            logger.info(f"SMS sent successfully. Response: {result}")

            return result

        except requests.Timeout:
            logger.error("Request timed out")
            raise
        except requests.RequestException as e:
            logger.error(f"Request failed: {e}")
            raise
        except json.JSONDecodeError:
            logger.error("Failed to parse response as JSON")
            raise

    def send_single_sms(self, to: str, message: str, sender_id: Optional[str] = None) -> dict:
        """
        Send SMS to a single recipient.

        Args:
            to: Phone number (e.g., '255712345678')
            message: The SMS message content
            sender_id: Optional sender ID override

        Returns:
            dict: Response from the API
        """
        return self.send_sms([to], message, sender_id)

# Convenience function for quick usage
def send_sms(to: List[str], message: str, api_key: Optional[str] = None,
             sender_id: Optional[str] = None) -> dict:
    """
    Quick function to send SMS without creating a service instance.

    Args:
        to: List of phone numbers
        message: SMS message
        api_key: Optional API key override
        sender_id: Optional sender ID override

    Returns:
        dict: API response
    """
    service = SMSService(api_key=api_key, sender_id=sender_id)
    return service.send_sms(to, message)

# Example usage
if __name__ == "__main__":
    # Example of sending SMS
    sms_service = SMSService()

    try:
        response = sms_service.send_sms(
            to=["255712345678", "255754321987"],
            message="Dear James, your payment is due on 2026-05-05."
        )
        print("SMS sent successfully:", response)
    except Exception as e:
        print("Failed to send SMS:", str(e))