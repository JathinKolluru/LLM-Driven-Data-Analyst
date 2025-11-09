"""
Code safety utilities for validating LLM-generated code before execution.

Implements static analysis checks to prevent dangerous operations.
"""

import re
from typing import List, Tuple


# Dangerous patterns that should be blocked
BLOCKED_PATTERNS = [
    r'\bimport\s+os\b',
    r'\bimport\s+subprocess\b',
    r'\bimport\s+sys\b',
    r'\bimport\s+requests\b',
    r'\bimport\s+urllib\b',
    r'\bfrom\s+os\s+import\b',
    r'\bfrom\s+subprocess\s+import\b',
    r'\bfrom\s+sys\s+import\b',
    r'\bopen\s*\(',
    r'\bfile\s*\(',
    r'\beval\s*\(',
    r'\bexec\s*\(',
    r'\b__import__\s*\(',
    r'\bcompile\s*\(',
    r'\bexecfile\s*\(',
    r'\binput\s*\(',
    r'\braw_input\s*\(',
    r'\bsubprocess\.',
    r'\bos\.system\s*\(',
    r'\bos\.popen\s*\(',
    r'\bos\.remove\s*\(',
    r'\bos\.rmdir\s*\(',
    r'\bos\.unlink\s*\(',
    r'\brequests\.',
    r'\burllib\.',
]

# Allowed imports (whitelist approach)
ALLOWED_IMPORTS = [
    'pandas',
    'numpy',
    'plotly',
    'plotly.express',
    'plotly.graph_objects',
    'pd',
    'np',
    'px',
    'go',
]


def validate_code_safety(code: str) -> Tuple[bool, List[str]]:
    """
    Validate that the generated code is safe to execute.
    
    Args:
        code: Python code string to validate
        
    Returns:
        Tuple of (is_safe: bool, errors: List[str])
        - is_safe: True if code passes all safety checks
        - errors: List of error messages describing safety violations
    """
    errors: List[str] = []
    
    # Check for blocked patterns
    for pattern in BLOCKED_PATTERNS:
        matches = re.findall(pattern, code, re.IGNORECASE)
        if matches:
            errors.append(
                f"Blocked pattern detected: {pattern} (found: {matches[0]})"
            )
    
    # Check imports (basic check - allow only whitelisted)
    import_lines = re.findall(r'^\s*(?:import|from)\s+(\S+)', code, re.MULTILINE)
    for imp in import_lines:
        # Extract base module name (before first dot)
        base_module = imp.split('.')[0]
        if base_module not in ALLOWED_IMPORTS and base_module not in ['']:
            # Allow empty string (from ... import ...)
            if not any(allowed in imp for allowed in ALLOWED_IMPORTS):
                errors.append(f"Import not allowed: {imp}")
    
    # Check for nested exec/eval (additional safety)
    exec_count = len(re.findall(r'\beval\s*\(', code, re.IGNORECASE))
    exec_count += len(re.findall(r'\bexec\s*\(', code, re.IGNORECASE))
    if exec_count > 0:
        errors.append("Use of eval() or exec() is not allowed")
    
    # Check for file operations
    if re.search(r'\bopen\s*\(', code, re.IGNORECASE):
        errors.append("File I/O operations are not allowed")
    
    is_safe = len(errors) == 0
    return is_safe, errors


def sanitize_code(code: str) -> str:
    """
    Attempt to sanitize code by removing dangerous patterns.
    
    Note: This is a best-effort approach. validate_code_safety should
    be the primary safety mechanism.
    
    Args:
        code: Python code string
        
    Returns:
        Sanitized code string
    """
    # Remove comments that might contain dangerous code
    lines = code.split('\n')
    sanitized_lines = []
    
    for line in lines:
        # Skip lines with dangerous patterns
        is_dangerous = any(
            re.search(pattern, line, re.IGNORECASE) for pattern in BLOCKED_PATTERNS
        )
        if not is_dangerous:
            sanitized_lines.append(line)
    
    return '\n'.join(sanitized_lines)

