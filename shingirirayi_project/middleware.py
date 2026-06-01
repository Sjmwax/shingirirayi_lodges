from django.contrib.auth.models import AnonymousUser
from django.utils.deprecation import MiddlewareMixin
from django.conf import settings
from datetime import datetime, timedelta


class SessionTimeoutMiddleware(MiddlewareMixin):
    """
    Middleware to automatically log out users after a period of inactivity.
    Tracks the last activity time and logs out the user if they exceed the idle timeout.
    """
    
    def process_request(self, request):
        if not request.user.is_authenticated:
            return None
        
        # Get the idle timeout from settings (default: 30 minutes = 1800 seconds)
        idle_timeout = getattr(settings, 'SESSION_IDLE_TIMEOUT', 1800)
        
        # Get current time
        now = datetime.now()
        
        # Check if there's a last activity time in the session
        last_activity_str = request.session.get('last_activity')
        
        if last_activity_str:
            try:
                # Parse the stored datetime
                last_activity = datetime.fromisoformat(last_activity_str)
                
                # Calculate time elapsed since last activity
                time_elapsed = (now - last_activity).total_seconds()
                
                # If idle time exceeds the timeout, log out the user
                if time_elapsed > idle_timeout:
                    # Flush the session (logout)
                    request.session.flush()
                    # Mark user as anonymous
                    request.user = AnonymousUser()
                    return None
            except (ValueError, TypeError):
                # If there's an issue parsing the datetime, continue
                pass
        
        # Update the last activity time for this request
        request.session['last_activity'] = now.isoformat()
        
        return None
