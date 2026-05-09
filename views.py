from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from .forms import BulkMessageForm
from .models import MessageLog
from students.models import Student
from results.models import StudentExamResult
from academics.models import Subject, Examination
import logging
import urllib3
import json
from django.conf import settings
from decimal import Decimal, InvalidOperation # Import InvalidOperation for Decimal errors
from urllib.parse import urlencode # Import urlencode for GET parameters

# Import the new summary helper function from results.views
from results.views import get_student_exam_summary_data


# Initialize logger for messaging module
logger = logging.getLogger(__name__)

# Initialize urllib3 PoolManager once
http = urllib3.PoolManager()

# --- SMS API Integration ---
def send_sms_api(recipient_number, message_body):
    """
    Revised function for DarSMS V1 Integrations API.
    Endpoint: https://dev.darsms.co.tz/api/v1/integrations/sms/send
    """
    # Use the API URL and Key from settings.py
    api_url = getattr(settings, 'DARSMS_API_URL', 'https://dev.darsms.co.tz/api/v1/integrations/sms/send')
    api_key = getattr(settings, 'DARSMS_API_KEY', 'darsms_a50ce01beec2823746d25e15694076c4dc478ed8fa4019ce')
    sender_id = getattr(settings, 'DARSMS_SENDER_ID', 'DARSMS')
    timeout = getattr(settings, 'DARSMS_TIMEOUT', 15)

    if not recipient_number or not message_body:
        return False, "Recipient number or message body is missing."

    # Format the number: 255XXXXXXXXX
    clean_number = str(recipient_number).strip().replace(" ", "").replace("+", "")
    if clean_number.startswith('0'):
        clean_number = '255' + clean_number[1:]
    elif not clean_number.startswith('255'):
        clean_number = '255' + clean_number

    # V1 Integrations API requires api_key INSIDE the JSON body
    payload = {
        "api_key": api_key,
        "sender_id": sender_id,
        "message": message_body,
        "phone": clean_number
    }

    try:
        # json is now imported correctly
        encoded_data = json.dumps(payload).encode('utf-8')
        
        # Adding Authorization header as well to resolve 401 Unauthorized errors
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': f'Bearer {api_key}',  # Common for V1 Integrations
            'api-key': api_key                     # Fallback header
        }

        response = http.request(
            'POST',
            api_url,
            body=encoded_data,
            headers=headers,
            timeout=timeout
        )

        response_text = response.data.decode('utf-8').strip()
        
        if response.status in [200, 201]:
            # DarSMS returns a JSON string like {"success": true, "message": "..."}
            if '"success":true' in response_text.lower() or '"status":"success"' in response_text.lower():
                logger.info(f"SMS Sent successfully to {clean_number}")
                return True, response_text
            else:
                logger.warning(f"API returned success code but failure body: {response_text}")
                return False, response_text
        else:
            error_msg = f"API Error {response.status}: {response_text}"
            logger.error(error_msg)
            return False, error_msg

    except Exception as e:
        error_msg = f"Connection failed: {str(e)}"
        logger.error(error_msg, exc_info=True)
        return False, error_msg
        
# Placeholder for actual Email sending functions
@login_required
@permission_required('students.add_student', raise_exception=True)
def send_email_api(recipient, subject, body):
    """
    Placeholder function for sending Email.
    Replace with actual API integration.
    """
    try:
        logger.info(f"SIMULATED Email sent to {recipient} with subject '{subject}': {body[:50]}...")
        return True, "Sent"
    except Exception as e:
        logger.error(f"Error sending Email to {recipient}: {e}")
        return False, f"Failed: {str(e)}"

@login_required
@permission_required('students.add_student', raise_exception=True)
def send_bulk_messages(request):
    """View to send bulk messages including optional exam results."""
    if request.method == 'POST':
        form = BulkMessageForm(request.POST)
        if form.is_valid():
            message_type = form.cleaned_data['message_type']
            message_subject = form.cleaned_data['message_subject']
            message_body_template = form.cleaned_data['message_body']
            target_classes = form.cleaned_data['target_classes']
            manual_recipients = form.cleaned_data['manual_recipients']
            include_exam_results = form.cleaned_data['include_exam_results']
            examination = form.cleaned_data['examination']

            recipients_info = {}

            if target_classes:
                students_in_classes = Student.objects.filter(current_class__in=target_classes, is_active=True)
                for student in students_in_classes:
                    if message_type == 'SMS' and student.parent_phone_number:
                        recipients_info[student.parent_phone_number] = student
                    elif message_type == 'EMAIL' and student.parent_email:
                        recipients_info[student.parent_email] = student

            if manual_recipients:
                manual_contacts = [c.strip() for c in manual_recipients.split(',') if c.strip()]
                for contact in manual_contacts:
                    if contact not in recipients_info:
                        recipients_info[contact] = None

            if not recipients_info:
                messages.warning(request, "No recipients found.")
                return render(request, 'messaging/send_messages.html', {'form': form})

            sent_count = 0
            failed_count = 0
            recipient_status_log = []

            for recipient_contact, student in recipients_info.items():
                final_message_parts = []
                
                # Greeting
                if student:
                    final_message_parts.append(f"Mzazi wa {student.first_name},")
                else:
                    final_message_parts.append("Ndg/Mzazi,")

                # Custom Body
                if message_body_template:
                    final_message_parts.append(message_body_template)

                # --- EXAM RESULTS LOGIC ---
                if student and include_exam_results and examination:
                    try:
                        summary_data = get_student_exam_summary_data(student, examination)
                        
                        # Use .get() to avoid KeyError if the key is missing
                        student_results = summary_data.get('student_results_list')
                        
                        # FALLBACK: If the helper function didn't return the list, query it manually here
                        if student_results is None:
                            student_results = StudentExamResult.objects.filter(
                                student=student, 
                                examination=examination,
                                marks_obtained__isnull=False
                            ).select_related('subject')

                        avg = summary_data.get('average_marks', '0.0')
                        div = summary_data.get('division', 'INC')
                        pts = summary_data.get('total_points', 'INC')

                        if student_results:
                            results_summary = f"\nMATOKEO ya {examination.name}: "
                            scores = []
                            for r in student_results:
                                # Safe conversion to int for marks to keep SMS short
                                try:
                                    mark_val = int(float(str(r.marks_obtained)))
                                except (ValueError, TypeError):
                                    mark_val = r.marks_obtained
                                
                                scores.append(f"{r.subject.name[:3].upper()}: {mark_val}")
                            
                            results_summary += ", ".join(scores)
                            results_summary += f". WASTANI: {avg}, DIV: {div}, PTS: {pts}."
                            final_message_parts.append(results_summary)
                        else:
                            final_message_parts.append(f"\nMatokeo ya {examination.name} bado hayajaingizwa.")

                    except Exception as e:
                        logger.error(f"Error processing results for {student}: {e}")
                        final_message_parts.append("\n(Hitilafu ilitokea wakati wa kupata matokeo)")

                final_message_body = " ".join(final_message_parts)
                
                success = False
                status_text = "Failed"

                if message_type == 'SMS':
                    success, status_text = send_sms_api(recipient_contact, final_message_body)
                elif message_type == 'EMAIL':
                    success, status_text = True, "Email Sent"

                if success:
                    sent_count += 1
                else:
                    failed_count += 1
                
                recipient_status_log.append(f"{recipient_contact}: {status_text}")

            # Create log entry
            MessageLog.objects.create(
                sender=request.user,
                message_type=message_type,
                subject=message_subject,
                body=message_body_template,
                recipients_list=", ".join(recipients_info.keys()),
                status=f"Sent: {sent_count}, Failed: {failed_count}"
            )
            
            messages.success(request, f"Processing complete. Sent: {sent_count}, Failed: {failed_count}.")
            return redirect('send_bulk_messages')
    else:
        form = BulkMessageForm()

    return render(request, 'messaging/send_messages.html', {'form': form})

@login_required
@permission_required('students.add_student', raise_exception=True)
def check_sms_balance(request):
    """
    Checks balance using V1 API Key.
    """
    balance = Decimal('0.00')
    api_url = "https://dev.darsms.co.tz/api/v1/integrations/sms/balance"
    api_key = getattr(settings, 'DARSMS_API_KEY', '')

    try:
        # For balance check, we provide the key in the URL as a query parameter
        query_params = urlencode({'api_key': api_key})
        full_url = f"{api_url}?{query_params}"
        
        # Also provide the header for consistency
        headers = {
            'Accept': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        
        response = http.request('GET', full_url, headers=headers)
        response_text = response.data.decode('utf-8').strip()

        try:
            data = json.loads(response_text)
            balance_val = data.get('balance') or data.get('credit') or data.get('data', {}).get('balance', 0)
            balance = Decimal(str(balance_val))
            messages.success(request, f"Current SMS Balance: {balance}")
        except (json.JSONDecodeError, ValueError, TypeError):
            messages.error(request, f"Failed to parse balance. Response: {response_text}")

    except Exception as e:
        messages.error(request, f"Could not fetch balance: {e}")

    return render(request, 'messaging/check_balance.html', {'sms_balance': balance})