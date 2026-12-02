"""
Interpreter do Speethon
"""

from typing import Any, Dict, List, Optional
from parser import (
    Expr, Stmt, NumberExpr, StringExpr, BoolExpr, NoneExpr, VariableExpr,
    BinaryExpr, UnaryExpr, CallExpr, AssignExpr,
    ExpressionStmt, PrintStmt, BlockStmt, IfStmt, WhileStmt,
    FunctionStmt, ReturnStmt
)
from lexer import TokenType


class ReturnValue(Exception):
    def __init__(self, value):
        self.value = value


class SpeethonFunction:
    def __init__(self, declaration: FunctionStmt, closure: "Environment"):
        self.declaration = declaration
        self.closure = closure

    def call(self, interpreter: "Interpreter", arguments: List[Any]) -> Any:
        env = Environment(self.closure)
        for param, arg in zip(self.declaration.params, arguments):
            env.define(param, arg)
        
        try:
            interpreter.execute_block(self.declaration.body.statements, env)
        except ReturnValue as ret:
            return ret.value
        return None

    def __str__(self):
        return f"<função {self.declaration.name}>"


class Environment:
    def __init__(self, enclosing: Optional["Environment"] = None):
        self.values: Dict[str, Any] = {}
        self.enclosing = enclosing

    def define(self, name: str, value: Any):
        self.values[name] = value

    def get(self, name: str) -> Any:
        if name in self.values:
            return self.values[name]
        if self.enclosing:
            return self.enclosing.get(name)
        raise NameError(f"Variável '{name}' não definida")

    def assign(self, name: str, value: Any):
        if name in self.values:
            self.values[name] = value
            return
        if self.enclosing:
            self.enclosing.assign(name, value)
            return
        # Se não existe, define no escopo atual (estilo Python)
        self.values[name] = value


class Interpreter:
    def __init__(self):
        self.globals = Environment()
        self.environment = self.globals
        
        # Builtins
        self.globals.define("print", self._builtin_print)
        self.globals.define("range", range)
        self.globals.define("len", len)
        self.globals.define("int", int)
        self.globals.define("float", float)
        self.globals.define("str", str)
        self.globals.define("bool", bool)
        self.globals.define("abs", abs)
        self.globals.define("min", min)
        self.globals.define("max", max)
        self.globals.define("sum", sum)

    def _builtin_print(self, *args):
        print(*args)
        return None

    def interpret(self, statements: List[Stmt]):
        try:
            for stmt in statements:
                self.execute(stmt)
        except Exception as e:
            print(f"Erro em runtime: {e}")

    def execute(self, stmt: Stmt):
        if isinstance(stmt, ExpressionStmt):
            self.evaluate(stmt.expression)
        elif isinstance(stmt, PrintStmt):
            value = self.evaluate(stmt.expression)
            # Usa o print do ambiente (permite override em testes)
            printer = self.environment.get("print")
            printer(self.stringify(value))
        elif isinstance(stmt, BlockStmt):
            self.execute_block(stmt.statements, Environment(self.environment))
        elif isinstance(stmt, IfStmt):
            if self.is_truthy(self.evaluate(stmt.condition)):
                self.execute(stmt.then_branch)
            elif stmt.else_branch:
                self.execute(stmt.else_branch)
        elif isinstance(stmt, WhileStmt):
            while self.is_truthy(self.evaluate(stmt.condition)):
                self.execute(stmt.body)
        elif isinstance(stmt, FunctionStmt):
            function = SpeethonFunction(stmt, self.environment)
            self.environment.define(stmt.name, function)
        elif isinstance(stmt, ReturnStmt):
            value = None
            if stmt.value:
                value = self.evaluate(stmt.value)
            raise ReturnValue(value)
        else:
            raise RuntimeError(f"Tipo de statement desconhecido: {type(stmt)}")

    def execute_block(self, statements: List[Stmt], environment: Environment):
        previous = self.environment
        try:
            self.environment = environment
            for stmt in statements:
                self.execute(stmt)
        finally:
            self.environment = previous

    def evaluate(self, expr: Expr) -> Any:
        if isinstance(expr, NumberExpr):
            return expr.value
        if isinstance(expr, StringExpr):
            return expr.value
        if isinstance(expr, BoolExpr):
            return expr.value
        if isinstance(expr, NoneExpr):
            return None
        if isinstance(expr, VariableExpr):
            return self.environment.get(expr.name)
        if isinstance(expr, AssignExpr):
            value = self.evaluate(expr.value)
            self.environment.assign(expr.name, value)
            return value
        if isinstance(expr, UnaryExpr):
            right = self.evaluate(expr.right)
            if expr.operator.type == TokenType.MINUS:
                return -right
            if expr.operator.type == TokenType.NOT:
                return not self.is_truthy(right)
        if isinstance(expr, BinaryExpr):
            left = self.evaluate(expr.left)
            right = self.evaluate(expr.right)
            op = expr.operator.type
            
            if op == TokenType.PLUS:
                return left + right
            if op == TokenType.MINUS:
                return left - right
            if op == TokenType.STAR:
                return left * right
            if op == TokenType.SLASH:
                return left / right
            if op == TokenType.PERCENT:
                return left % right
            if op == TokenType.EQUAL_EQUAL:
                return left == right
            if op == TokenType.BANG_EQUAL:
                return left != right
            if op == TokenType.LESS:
                return left < right
            if op == TokenType.LESS_EQUAL:
                return left <= right
            if op == TokenType.GREATER:
                return left > right
            if op == TokenType.GREATER_EQUAL:
                return left >= right
            if op == TokenType.AND:
                return self.is_truthy(left) and self.is_truthy(right)
            if op == TokenType.OR:
                return self.is_truthy(left) or self.is_truthy(right)
        
        if isinstance(expr, CallExpr):
            callee = self.evaluate(expr.callee)
            args = [self.evaluate(arg) for arg in expr.args]
            
            if isinstance(callee, SpeethonFunction):
                if len(args) != len(callee.declaration.params):
                    raise RuntimeError(f"Esperado {len(callee.declaration.params)} argumentos, recebeu {len(args)}")
                return callee.call(self, args)
            
            # Builtin ou função Python
            if callable(callee):
                return callee(*args)
            
            raise RuntimeError(f"Só se pode chamar funções, recebeu {type(callee)}")
        
        raise RuntimeError(f"Expressão desconhecida: {type(expr)}")

    def is_truthy(self, value: Any) -> bool:
        if value is None:
            return False
        if isinstance(value, bool):
            return value
        return True

    def stringify(self, value: Any) -> str:
        if value is None:
            return "None"
        if isinstance(value, bool):
            return "True" if value else "False"
        return str(value)
