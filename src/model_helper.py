"""
Helper function for model initialization with error handling
"""
import google.generativeai as genai

def get_model(model_name: str, api_key: str):
    """
    Get a Gemini model with fallback to gemini-pro if model not found.
    
    Args:
        model_name: The model name to use
        api_key: The API key
        
    Returns:
        GenerativeModel instance
    """
    genai.configure(api_key=api_key)
    
    # Try different model name formats
    # The API might accept different formats
    model_variants = [
        model_name,  # Try original first
        f"models/{model_name}",  # Try with models/ prefix
        model_name.replace("-latest", ""),  # Try without -latest suffix
        f"models/{model_name.replace('-latest', '')}",  # Try without -latest with prefix
    ]
    
    # Special handling for gemini-2.5 models
    if "gemini-2.5" in model_name:
        model_variants = [
            model_name,  # Try exact name first
            f"models/{model_name}",  # Then with models/ prefix
        ] + model_variants
    # Special handling for gemini-2.0-flash-exp
    elif "gemini-2.0-flash-exp" in model_name:
        model_variants = [
            "gemini-2.0-flash-exp",  # Try exact name first
            "models/gemini-2.0-flash-exp",  # Then with models/ prefix
        ] + model_variants
    
    # Remove duplicates while preserving order
    seen = set()
    model_variants = [x for x in model_variants if not (x in seen or seen.add(x))]
    
    for api_model_name in model_variants:
        try:
            return genai.GenerativeModel(api_model_name)
        except Exception as e:
            error_str = str(e).lower()
            # If it's a "not found" error, try next variant
            if "not found" in error_str or "404" in error_str or "notfound" in error_str:
                continue
            # If it's a different error, raise it
            raise
    
    # If all variants failed, fallback to gemini-pro
    if model_name not in ["gemini-pro", "gemini-2.0-flash-exp", "gemini-2.5-flash", "gemini-2.5-pro"]:
        print(f"⚠️  Model {model_name} not found in any format, using 'gemini-pro' instead")
        return genai.GenerativeModel("gemini-pro")
    else:
        # If gemini-pro also failed, raise the error
        raise ValueError(f"Model {model_name} not found and fallback failed")

