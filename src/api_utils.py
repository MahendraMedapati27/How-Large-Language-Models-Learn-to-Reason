"""
Utility functions for API calls with rate limit handling and retries.
"""
import time
import random
import re
from typing import Callable, Any, Optional

try:
    from google.api_core import exceptions as google_exceptions
except ImportError:
    # Fallback if google.api_core not available
    class google_exceptions:
        class ResourceExhausted(Exception):
            pass

def extract_retry_after(error_message: str) -> Optional[float]:
    """
    Extract retry-after time from error message.
    
    Args:
        error_message: The error message string
    
    Returns:
        Retry time in seconds, or None if not found
    """
    # Look for patterns like "Please retry in 9.79s" or "retry after 10 seconds"
    patterns = [
        r'retry in ([\d.]+)s',
        r'retry after ([\d.]+) seconds?',
        r'Please retry in ([\d.]+)',
        r'retry_after.*?(\d+(?:\.\d+)?)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, error_message, re.IGNORECASE)
        if match:
            try:
                return float(match.group(1))
            except (ValueError, IndexError):
                continue
    
    return None

def is_daily_quota_exceeded(error_message: str) -> bool:
    """
    Check if error is due to daily quota limit (can't be retried).
    
    Args:
        error_message: The error message string
    
    Returns:
        True if it's a daily quota limit
    """
    error_lower = error_message.lower()
    daily_indicators = [
        "per day",
        "daily quota",
        "daily limit",
        "quota exceeded",
        "free_tier_requests",
        "perday",
    ]
    
    return any(indicator in error_lower for indicator in daily_indicators)

def call_with_retry(
    func: Callable,
    max_retries: int = 5,
    initial_delay: float = 1.0,
    max_delay: float = 300.0,  # Increased to 5 minutes
    backoff_factor: float = 2.0,
    *args,
    **kwargs
) -> Any:
    """
    Call a function with exponential backoff retry logic for rate limit errors.
    
    Args:
        func: The function to call
        max_retries: Maximum number of retry attempts
        initial_delay: Initial delay in seconds before first retry
        max_delay: Maximum delay in seconds between retries (default: 5 minutes)
        backoff_factor: Multiplier for exponential backoff
        *args: Positional arguments to pass to func
        **kwargs: Keyword arguments to pass to func
    
    Returns:
        The result of calling func(*args, **kwargs)
    
    Raises:
        The last exception if all retries fail
    """
    last_exception = None
    
    for attempt in range(max_retries + 1):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            error_str = str(e).lower()
            error_message = str(e)
            
            # Check if it's a rate limit error (429)
            is_rate_limit = (
                "429" in error_message or 
                "resource exhausted" in error_str or 
                "rate limit" in error_str or
                "quota" in error_str
            )
            
            if is_rate_limit:
                last_exception = e
                
                # Check if it's a daily quota limit (can't retry)
                if is_daily_quota_exceeded(error_message):
                    raise Exception(
                        f"❌ Daily quota limit exceeded. "
                        f"The free tier has a limit of 50 requests per day. "
                        f"Please wait until tomorrow or upgrade your API plan. "
                        f"\n\nError: {error_message[:200]}"
                    )
                
                # Try to extract retry-after time from error message
                retry_after = extract_retry_after(error_message)
                
                if attempt < max_retries:
                    if retry_after:
                        # Use the suggested retry time from the API
                        delay = min(retry_after + 1.0, max_delay)  # Add 1 second buffer
                        print(f"⚠️  Rate limit hit (429). API suggests retrying in {retry_after:.1f}s. Waiting {delay:.1f}s... (attempt {attempt + 1}/{max_retries})")
                    else:
                        # Calculate delay with exponential backoff and jitter
                        delay = min(initial_delay * (backoff_factor ** attempt), max_delay)
                        jitter = random.uniform(0, delay * 0.1)  # Add 10% jitter
                        delay = delay + jitter
                        print(f"⚠️  Rate limit hit (429). Retrying in {delay:.1f}s (attempt {attempt + 1}/{max_retries})...")
                    
                    time.sleep(delay)
                    continue
                else:
                    # Last attempt failed
                    if retry_after:
                        raise Exception(
                            f"Rate limit exceeded after {max_retries} retries. "
                            f"API suggests waiting {retry_after:.1f} seconds. "
                            f"Please wait and try again later. "
                            f"\n\nError: {error_message[:200]}"
                        )
                    else:
                        raise Exception(
                            f"Rate limit exceeded after {max_retries} retries. "
                            f"Please wait a few minutes and try again. "
                            f"\n\nError: {error_message[:200]}"
                        )
            else:
                # Not a rate limit error, re-raise immediately
                raise
    
    # If we get here, all retries failed
    if last_exception:
        raise last_exception
    raise Exception("Unknown error occurred")

def safe_api_call(model, prompt, generation_config, retry=True, max_retries=5):
    """
    Make an API call with retry logic.
    
    Args:
        model: The GenerativeModel instance
        prompt: The prompt to send
        generation_config: Generation configuration
        retry: Whether to use retry logic (default: True)
        max_retries: Maximum number of retries (default: 5)
    
    Returns:
        The response text
    """
    if retry:
        def _call():
            response = model.generate_content(prompt, generation_config=generation_config)
            return response.text.strip()
        
        return call_with_retry(_call, max_retries=max_retries, initial_delay=2.0, max_delay=300.0)
    else:
        response = model.generate_content(prompt, generation_config=generation_config)
        return response.text.strip()

