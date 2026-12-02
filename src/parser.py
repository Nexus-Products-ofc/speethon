"""
Parser do Speethon (Recursive Descent)
"""

from typing import List, Optional, Any
from lexer import Token, TokenType, Lexer


class Expr:
    pass


class NumberExpr(Expr):
    def __init__(self, value):
        self.value = value


class StringExpr(Expr):
    def __init__(self, value):
        self.value = value


class BoolExpr(Expr):
    def __init__(self, value):
        self.value = value


class NoneExpr(Expr):
    pass


class VariableExpr(Expr):
    def __init__(self, name: str):
        self.name = name


class BinaryExpr(Expr):
    def __init__(self, left: Expr, operator: Token, right: Expr):
        self.left = left
        self.operator = operator
        self.right = right


class UnaryExpr(Expr):
    def __init__(self, operator: Token, right: Expr):
        self.operator = operator
        self.right = right


class CallExpr(Expr):
    def __init__(self, callee: Expr, args: List[Expr]):
        self.callee = callee
        self.args = args


class AssignExpr(Expr):
    def __init__(self, name: str, value: Expr):
        self.name = name
        self.value = value


class Stmt:
    pass


class ExpressionStmt(Stmt):
    def __init__(self, expression: Expr):
        self.expression = expression


class PrintStmt(Stmt):
    def __init__(self, expression: Expr):
        self.expression = expression


class BlockStmt(Stmt):
    def __init__(self, statements: List[Stmt]):
        self.statements = statements


class IfStmt(Stmt):
    def __init__(self, condition: Expr, then_branch: Stmt, else_branch: Optional[Stmt] = None):
        self.condition = condition
        self.then_branch = then_branch
        self.else_branch = else_branch


class WhileStmt(Stmt):
    def __init__(self, condition: Expr, body: Stmt):
        self.condition = condition
        self.body = body


class FunctionStmt(Stmt):
    def __init__(self, name: str, params: List[str], body: BlockStmt):
        self.name = name
        self.params = params
        self.body = body


class ReturnStmt(Stmt):
    def __init__(self, value: Optional[Expr] = None):
        self.value = value


class VarStmt(Stmt):
    def __init__(self, name: str, initializer: Optional[Expr] = None):
        self.name = name
        self.initializer = initializer


class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.current = 0

    def is_at_end(self) -> bool:
        return self.peek().type == TokenType.EOF

    def peek(self) -> Token:
        return self.tokens[self.current]

    def previous(self) -> Token:
        return self.tokens[self.current - 1]

    def advance(self) -> Token:
        if not self.is_at_end():
            self.current += 1
        return self.previous()

    def check(self, type: TokenType) -> bool:
        if self.is_at_end():
            return False
        return self.peek().type == type

    def match(self, *types: TokenType) -> bool:
        for t in types:
            if self.check(t):
                self.advance()
                return True
        return False

    def consume(self, type: TokenType, message: str) -> Token:
        if self.check(type):
            return self.advance()
        raise SyntaxError(f"{message} na linha {self.peek().line}")

    def synchronize(self):
        self.advance()
        while not self.is_at_end():
            if self.previous().type == TokenType.NEWLINE:
                return
            if self.peek().type in (TokenType.DEF, TokenType.IF, TokenType.WHILE, TokenType.PRINT, TokenType.RETURN):
                return
            self.advance()

    # ========== Expressões ==========

    def expression(self) -> Expr:
        return self.assignment()

    def assignment(self) -> Expr:
        expr = self.or_expr()

        if self.match(TokenType.EQUAL):
            equals = self.previous()
            value = self.assignment()
            if isinstance(expr, VariableExpr):
                return AssignExpr(expr.name, value)
            raise SyntaxError(f"Atribuição inválida na linha {equals.line}")

        return expr

    def or_expr(self) -> Expr:
        expr = self.and_expr()
        while self.match(TokenType.OR):
            op = self.previous()
            right = self.and_expr()
            expr = BinaryExpr(expr, op, right)
        return expr

    def and_expr(self) -> Expr:
        expr = self.equality()
        while self.match(TokenType.AND):
            op = self.previous()
            right = self.equality()
            expr = BinaryExpr(expr, op, right)
        return expr

    def equality(self) -> Expr:
        expr = self.comparison()
        while self.match(TokenType.EQUAL_EQUAL, TokenType.BANG_EQUAL):
            op = self.previous()
            right = self.comparison()
            expr = BinaryExpr(expr, op, right)
        return expr

    def comparison(self) -> Expr:
        expr = self.term()
        while self.match(TokenType.LESS, TokenType.LESS_EQUAL, TokenType.GREATER, TokenType.GREATER_EQUAL):
            op = self.previous()
            right = self.term()
            expr = BinaryExpr(expr, op, right)
        return expr

    def term(self) -> Expr:
        expr = self.factor()
        while self.match(TokenType.PLUS, TokenType.MINUS):
            op = self.previous()
            right = self.factor()
            expr = BinaryExpr(expr, op, right)
        return expr

    def factor(self) -> Expr:
        expr = self.unary()
        while self.match(TokenType.STAR, TokenType.SLASH, TokenType.PERCENT):
            op = self.previous()
            right = self.unary()
            expr = BinaryExpr(expr, op, right)
        return expr

    def unary(self) -> Expr:
        if self.match(TokenType.NOT, TokenType.MINUS):
            op = self.previous()
            right = self.unary()
            return UnaryExpr(op, right)
        return self.call()

    def call(self) -> Expr:
        expr = self.primary()
        while True:
            if self.match(TokenType.LPAREN):
                expr = self.finish_call(expr)
            else:
                break
        return expr

    def finish_call(self, callee: Expr) -> Expr:
        args = []
        if not self.check(TokenType.RPAREN):
            args.append(self.expression())
            while self.match(TokenType.COMMA):
                args.append(self.expression())
        self.consume(TokenType.RPAREN, "Esperado ')' após argumentos")
        return CallExpr(callee, args)

    def primary(self) -> Expr:
        if self.match(TokenType.FALSE):
            return BoolExpr(False)
        if self.match(TokenType.TRUE):
            return BoolExpr(True)
        if self.match(TokenType.NONE):
            return NoneExpr()
        if self.match(TokenType.NUMBER):
            return NumberExpr(self.previous().literal)
        if self.match(TokenType.STRING):
            return StringExpr(self.previous().literal)
        if self.match(TokenType.IDENTIFIER):
            return VariableExpr(self.previous().lexeme)
        if self.match(TokenType.LPAREN):
            expr = self.expression()
            self.consume(TokenType.RPAREN, "Esperado ')' após expressão")
            return expr
        raise SyntaxError(f"Expressão esperada na linha {self.peek().line}")

    # ========== Statements ==========

    def parse(self) -> List[Stmt]:
        statements = []
        while not self.is_at_end():
            # Pula newlines extras
            while self.match(TokenType.NEWLINE):
                pass
            if self.is_at_end():
                break
            stmt = self.declaration()
            if stmt:
                statements.append(stmt)
        return statements

    def declaration(self) -> Optional[Stmt]:
        try:
            if self.match(TokenType.DEF):
                return self.function()
            return self.statement()
        except SyntaxError as e:
            print(f"Erro de sintaxe: {e}")
            self.synchronize()
            return None

    def function(self) -> FunctionStmt:
        name = self.consume(TokenType.IDENTIFIER, "Esperado nome da função").lexeme
        self.consume(TokenType.LPAREN, "Esperado '(' após nome da função")
        params = []
        if not self.check(TokenType.RPAREN):
            params.append(self.consume(TokenType.IDENTIFIER, "Esperado nome do parâmetro").lexeme)
            while self.match(TokenType.COMMA):
                params.append(self.consume(TokenType.IDENTIFIER, "Esperado nome do parâmetro").lexeme)
        self.consume(TokenType.RPAREN, "Esperado ')' após parâmetros")
        self.consume(TokenType.COLON, "Esperado ':' após definição de função")
        self.match(TokenType.NEWLINE)  # opcional
        self.consume(TokenType.INDENT, "Esperado bloco indentado na função")
        body = self.block()
        return FunctionStmt(name, params, body)

    def statement(self) -> Stmt:
        if self.match(TokenType.PRINT):
            return self.print_statement()
        if self.match(TokenType.IF):
            return self.if_statement()
        if self.match(TokenType.WHILE):
            return self.while_statement()
        if self.match(TokenType.RETURN):
            return self.return_statement()
        if self.match(TokenType.INDENT):
            return self.block()
        return self.expression_statement()

    def print_statement(self) -> PrintStmt:
        # Suporta print(expr) e print expr (estilo antigo)
        if self.match(TokenType.LPAREN):
            value = self.expression()
            self.consume(TokenType.RPAREN, "Esperado ')' após print")
        else:
            value = self.expression()
        self.match(TokenType.NEWLINE)
        return PrintStmt(value)

    def if_statement(self) -> IfStmt:
        condition = self.expression()
        self.consume(TokenType.COLON, "Esperado ':' após condição do if")
        self.match(TokenType.NEWLINE)
        then_branch = self.statement()
        
        else_branch = None
        # Pula newlines
        while self.match(TokenType.NEWLINE):
            pass
        
        if self.match(TokenType.ELIF):
            # Transforma elif em else if
            else_branch = self.if_statement()
        elif self.match(TokenType.ELSE):
            self.consume(TokenType.COLON, "Esperado ':' após else")
            self.match(TokenType.NEWLINE)
            else_branch = self.statement()
        
        return IfStmt(condition, then_branch, else_branch)

    def while_statement(self) -> WhileStmt:
        condition = self.expression()
        self.consume(TokenType.COLON, "Esperado ':' após condição do while")
        self.match(TokenType.NEWLINE)
        body = self.statement()
        return WhileStmt(condition, body)

    def return_statement(self) -> ReturnStmt:
        value = None
        if not self.check(TokenType.NEWLINE) and not self.check(TokenType.DEDENT):
            value = self.expression()
        self.match(TokenType.NEWLINE)
        return ReturnStmt(value)

    def expression_statement(self) -> Stmt:
        expr = self.expression()
        self.match(TokenType.NEWLINE)
        return ExpressionStmt(expr)

    def block(self) -> BlockStmt:
        statements = []
        # Já consumimos o INDENT
        while not self.check(TokenType.DEDENT) and not self.is_at_end():
            while self.match(TokenType.NEWLINE):
                pass
            if self.check(TokenType.DEDENT) or self.is_at_end():
                break
            stmt = self.declaration()
            if stmt:
                statements.append(stmt)
        self.match(TokenType.DEDENT)
        return BlockStmt(statements)
