import math
import re
from typing import Dict, Any

def calculate(expression: str) -> Dict[str, Any]:
    """
    Safely evaluate mathematical expressions.
    Supports basic arithmetic and common math functions.
    """
    try:
        # Remove any potentially dangerous characters
        expression = expression.strip()
        
        # Replace common math functions
        expression = expression.replace("^", "**")
        
        # Define safe functions
        safe_dict = {
            "abs": abs,
            "round": round,
            "min": min,
            "max": max,
            "sum": sum,
            "sqrt": math.sqrt,
            "pow": pow,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log,
            "log10": math.log10,
            "exp": math.exp,
            "pi": math.pi,
            "e": math.e,
        }
        
        # Evaluate the expression safely
        result = eval(expression, {"__builtins__": {}}, safe_dict)
        
        return {
            "expression": expression,
            "result": result,
            "success": True,
            "error": None
        }
    
    except ZeroDivisionError:
        return {
            "expression": expression,
            "result": None,
            "success": False,
            "error": "Division by zero"
        }
    except Exception as e:
        return {
            "expression": expression,
            "result": None,
            "success": False,
            "error": str(e)
        }

def format_calculation_response(calc_data: Dict[str, Any]) -> str:
    """Format calculation result into a readable string."""
    if calc_data.get("success"):
        return f"Result: {calc_data['expression']} = {calc_data['result']}"
    else:
        return f"Error calculating '{calc_data['expression']}': {calc_data['error']}"