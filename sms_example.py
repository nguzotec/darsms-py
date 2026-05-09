#!/usr/bin/env python3
"""
Usage Example for SMS Service

This file demonstrates how to use the SMSService class from sms.py
to send SMS messages with phone numbers and messages.
"""

from sms import SMSService, send_sms

def main():
    # Initialize the SMS service
    sms_service = SMSService()

    # Example 1: Send SMS to multiple recipients
    print("Example 1: Sending SMS to multiple recipients")
    try:
        recipients = ["255786550809", "255786550809"]
        message = "Hello! This is a test message from our SMS service."

        response = sms_service.send_sms(
            to=recipients,
            message=message
        )
        print(f"✅ SMS sent successfully to {len(recipients)} recipients")
        print(f"Response: {response}")
    except Exception as e:
        print(f"❌ Failed to send SMS: {e}")

    print("\n" + "="*50 + "\n")

    # Example 2: Send SMS to a single recipient
    print("Example 2: Sending SMS to a single recipient")
    try:
        phone_number = "255786550809"
        message = "Dear customer, your order has been confirmed. Thank you!"

        response = sms_service.send_single_sms(
            to=phone_number,
            message=message
        )
        print(f"✅ SMS sent successfully to {phone_number}")
        print(f"Response: {response}")
    except Exception as e:
        print(f"❌ Failed to send SMS: {e}")

    print("\n" + "="*50 + "\n")

    # Example 3: Using the convenience function
    print("Example 3: Using the convenience function")
    try:
        recipients = ["255786550809"]
        message = "Quick SMS using the convenience function!"

        response = send_sms(
            to=recipients,
            message=message
        )
        print(f"✅ SMS sent successfully using convenience function")
        print(f"Response: {response}")
    except Exception as e:
        print(f"❌ Failed to send SMS: {e}")

    print("\n" + "="*50 + "\n")

    # Example 4: Custom sender ID
    print("Example 4: Using custom sender ID")
    try:
        phone_number = "255786550809"
        message = "This message has a custom sender ID."
        custom_sender = "MZENGA SEC"

        response = sms_service.send_single_sms(
            to=phone_number,
            message=message,
            sender_id=custom_sender
        )
        print(f"✅ SMS sent with custom sender ID: {custom_sender}")
        print(f"Response: {response}")
    except Exception as e:
        print(f"❌ Failed to send SMS: {e}")

    print("\n" + "="*50 + "\n")

    # Example 5: Handling errors
    print("Example 5: Demonstrating error handling")
    try:
        # This will fail due to empty message
        response = sms_service.send_sms(
            to=["255786550809"],
            message=""  # Empty message
        )
    except ValueError as e:
        print(f"✅ Caught validation error: {e}")

    try:
        # This will fail due to empty recipients
        response = sms_service.send_sms(
            to=[],  # Empty list
            message="This won't work"
        )
    except ValueError as e:
        print(f"✅ Caught validation error: {e}")

if __name__ == "__main__":
    main()
