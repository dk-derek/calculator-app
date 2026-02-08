"""Safe mathematical expression evaluator using AST parsing.

This module provides a secure calculator that evaluates mathematical expressions
without using eval(), which could execute arbitrary code. Instead, it parses the
expression into an Abstract Syntax Tree (AST) and evaluates it recursively,
only allowing safe mathematical operations.
"""

import ast
import math
import operator
from typing import Union

from app.core.exceptions import (
    InvalidExpressionError,
    SecurityError,
    UnsupportedOperationError,
)


class SafeCalculator:
    """Safe calculator that evaluates mathematical expressions using AST parsing.

    This calculator supports:
    - Basic arithmetic operators: +, -, *, /, //, %, **
    - Unary operators: +, -
    - Mathematical functions from the math module (sin, cos, sqrt, etc.)
    - Mathematical constants (pi, e, tau, etc.)
    - Safe built-in functions (abs, round, pow)

    The calculator prevents code execution by only allowing numeric constants,
    mathematical operators, and whitelisted functions.
    """

    # Binary operators mapping
    _BIN_OPS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.FloorDiv: operator.floordiv,
    }

    # Unary operators mapping
    _UNARY_OPS = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    # Safe functions and constants from math module
    _SAFE_NAMES = {k: getattr(math, k) for k in dir(math) if not k.startswith("__")}
    _SAFE_NAMES.update({"abs": abs, "round": round, "pow": pow})

    def evaluate(self, expression: str) -> Union[int, float]:
        """Evaluate a mathematical expression safely.

        Args:
            expression: The mathematical expression to evaluate.

        Returns:
            Union[int, float]: The result of the evaluation.

        Raises:
            InvalidExpressionError: If the expression has invalid syntax.
            UnsupportedOperationError: If unsupported operations are used.
            SecurityError: If potentially unsafe operations are attempted.
            ZeroDivisionError: If division by zero occurs.
            ValueError: If invalid values are encountered.

        Examples:
            >>> calc = SafeCalculator()
            >>> calc.evaluate("2 + 2")
            4
            >>> calc.evaluate("sin(pi/2)")
            1.0
            >>> calc.evaluate("sqrt(16) + 2**3")
            12.0
        """
        # Validate expression length
        if len(expression) > 1000:
            raise InvalidExpressionError(
                "Expression too long (maximum 1000 characters)"
            )

        # Parse the expression into AST
        try:
            node = ast.parse(expression, mode="eval")
        except SyntaxError as e:
            raise InvalidExpressionError(f"Invalid syntax: {e}") from e

        # Evaluate the AST
        try:
            return self._eval_node(node)
        except ZeroDivisionError:
            raise
        except (InvalidExpressionError, UnsupportedOperationError, SecurityError):
            raise
        except Exception as e:
            raise InvalidExpressionError(f"Evaluation error: {e}") from e

    def _eval_node(self, node: ast.AST) -> Union[int, float]:
        """Recursively evaluate an AST node.

        Args:
            node: The AST node to evaluate.

        Returns:
            Union[int, float]: The evaluated result.

        Raises:
            InvalidExpressionError: If the node type is not supported.
            UnsupportedOperationError: If unsupported operations are used.
            SecurityError: If potentially unsafe operations are attempted.
        """
        # Handle Expression wrapper
        if isinstance(node, ast.Expression):
            return self._eval_node(node.body)

        # Handle numeric constants
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise SecurityError(
                f"Only numeric constants allowed, got: {type(node.value).__name__}"
            )

        # Handle binary operations (e.g., 2 + 3)
        if isinstance(node, ast.BinOp):
            op_type = type(node.op)
            if op_type not in self._BIN_OPS:
                raise UnsupportedOperationError(
                    f"Unsupported binary operator: {op_type.__name__}"
                )

            left = self._eval_node(node.left)
            right = self._eval_node(node.right)

            try:
                return self._BIN_OPS[op_type](left, right)
            except ZeroDivisionError:
                raise ZeroDivisionError(f"Division by zero: {left} / {right}")
            except Exception as e:
                raise InvalidExpressionError(
                    f"Error in operation {left} {op_type.__name__} {right}: {e}"
                ) from e

        # Handle unary operations (e.g., -5, +3)
        if isinstance(node, ast.UnaryOp):
            op_type = type(node.op)
            if op_type not in self._UNARY_OPS:
                raise UnsupportedOperationError(
                    f"Unsupported unary operator: {op_type.__name__}"
                )

            operand = self._eval_node(node.operand)
            return self._UNARY_OPS[op_type](operand)

        # Handle function calls (e.g., sin(x), sqrt(y))
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise SecurityError("Only simple function calls are allowed")

            func_name = node.func.id
            if func_name not in self._SAFE_NAMES:
                raise UnsupportedOperationError(
                    f"Function '{func_name}' is not allowed. "
                    f"Available functions: {', '.join(sorted(self._SAFE_NAMES.keys()))}"
                )

            # Evaluate arguments
            args = [self._eval_node(arg) for arg in node.args]

            # Call the function
            try:
                return self._SAFE_NAMES[func_name](*args)
            except Exception as e:
                raise InvalidExpressionError(
                    f"Error calling {func_name}({', '.join(map(str, args))}): {e}"
                ) from e

        # Handle named constants (e.g., pi, e)
        if isinstance(node, ast.Name):
            if node.id not in self._SAFE_NAMES:
                raise UnsupportedOperationError(
                    f"Name '{node.id}' is not defined. "
                    f"Available constants: {', '.join(sorted(self._SAFE_NAMES.keys()))}"
                )
            value = self._SAFE_NAMES[node.id]
            # Ensure it's a constant, not a function
            if callable(value):
                raise InvalidExpressionError(
                    f"'{node.id}' is a function and must be called with parentheses"
                )
            return value

        # Handle tuples (for functions that accept multiple arguments)
        if isinstance(node, ast.Tuple):
            return tuple(self._eval_node(elt) for elt in node.elts)

        # Unsupported node type
        raise SecurityError(
            f"Unsupported expression type: {type(node).__name__}. "
            "Only mathematical expressions are allowed."
        )
