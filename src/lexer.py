"""
Lexer do Speethon
"""

from enum import Enum, auto
from dataclasses import dataclass
from typing import List, Optional


class TokenType(Enum):
    # Literais
    NUMBER = auto()
    STRING = auto()
    IDENTIFIER = auto()
    
    # Keywords
    PRINT = auto()
    IF = auto()
    ELSE = auto()
    ELIF = auto()
    WHILE = auto()
    FOR = auto()
    IN = auto()
    DEF = auto()
    RETURN = auto()
    TRUE = auto()
    FALSE = auto()
    NONE = auto()
    AND = auto()
    OR = auto()
    NOT = auto()
    
    # Operadores
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    PERCENT = auto()
    EQUAL = auto()          # =
    EQUAL_EQUAL = auto()    # ==
    BANG_EQUAL = auto()     # !=
    LESS = auto()
    LESS_EQUAL = auto()
    GREATER = auto()
    GREATER_EQUAL = auto()
    
    # Delimitadores
    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    LBRACKET = auto()
    RBRACKET = auto()
    COMMA = auto()
    COLON = auto()
    SEMICOLON = auto()
    DOT = auto()
    
    # Especiais
    NEWLINE = auto()
    INDENT = auto()
    DEDENT = auto()
    EOF = auto()


@dataclass
class Token:
    type: TokenType
    lexeme: str
    literal: any
    line: int
    column: int

    def __repr__(self):
        return f"Token({self.type.name}, {self.lexeme!r}, line={self.line})"


KEYWORDS = {
    "print": TokenType.PRINT,
    "if": TokenType.IF,
    "else": TokenType.ELSE,
    "elif": TokenType.ELIF,
    "while": TokenType.WHILE,
    "for": TokenType.FOR,
    "in": TokenType.IN,
    "def": TokenType.DEF,
    "return": TokenType.RETURN,
    "True": TokenType.TRUE,
    "False": TokenType.FALSE,
    "None": TokenType.NONE,
    "and": TokenType.AND,
    "or": TokenType.OR,
    "not": TokenType.NOT,
}


class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.tokens: List[Token] = []
        self.start = 0
        self.current = 0
        self.line = 1
        self.column = 1
        self.start_column = 1
        
        # Para indentação estilo Python
        self.indent_stack = [0]
        self.at_line_start = True

    def is_at_end(self) -> bool:
        return self.current >= len(self.source)

    def advance(self) -> str:
        char = self.source[self.current]
        self.current += 1
        self.column += 1
        return char

    def peek(self) -> str:
        if self.is_at_end():
            return "\0"
        return self.source[self.current]

    def peek_next(self) -> str:
        if self.current + 1 >= len(self.source):
            return "\0"
        return self.source[self.current + 1]

    def match(self, expected: str) -> bool:
        if self.is_at_end() or self.source[self.current] != expected:
            return False
        self.current += 1
        self.column += 1
        return True

    def add_token(self, type: TokenType, literal=None):
        text = self.source[self.start:self.current]
        self.tokens.append(Token(type, text, literal, self.line, self.start_column))

    def skip_whitespace(self):
        while not self.is_at_end():
            c = self.peek()
            if c in " \t\r":
                self.advance()
            elif c == "#":
                while self.peek() != "\n" and not self.is_at_end():
                    self.advance()
            else:
                break

    def string(self):
        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == "\n":
                self.line += 1
            self.advance()

        if self.is_at_end():
            raise SyntaxError(f"String não terminada na linha {self.line}")

        self.advance()  # fecha "
        value = self.source[self.start + 1:self.current - 1]
        self.add_token(TokenType.STRING, value)

    def number(self):
        while self.peek().isdigit():
            self.advance()

        if self.peek() == "." and self.peek_next().isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()

        text = self.source[self.start:self.current]
        if "." in text:
            self.add_token(TokenType.NUMBER, float(text))
        else:
            self.add_token(TokenType.NUMBER, int(text))

    def identifier(self):
        while self.peek().isalnum() or self.peek() == "_":
            self.advance()

        text = self.source[self.start:self.current]
        type = KEYWORDS.get(text, TokenType.IDENTIFIER)
        literal = None
        if type == TokenType.TRUE:
            literal = True
        elif type == TokenType.FALSE:
            literal = False
        elif type == TokenType.NONE:
            literal = None
        self.add_token(type, literal)

    def handle_indentation(self):
        """Processa indentação no início da linha."""
        indent = 0
        while self.peek() in " \t":
            if self.peek() == " ":
                indent += 1
            else:  # tab
                indent += 4
            self.advance()

        # Se a linha for vazia ou comentário, ignora
        if self.peek() in "\n#" or self.is_at_end():
            return

        current_indent = self.indent_stack[-1]

        if indent > current_indent:
            self.indent_stack.append(indent)
            self.add_token(TokenType.INDENT)
        elif indent < current_indent:
            while self.indent_stack and self.indent_stack[-1] > indent:
                self.indent_stack.pop()
                self.add_token(TokenType.DEDENT)
            if not self.indent_stack or self.indent_stack[-1] != indent:
                raise SyntaxError(f"Indentação inconsistente na linha {self.line}")

    def scan_token(self):
        self.start = self.current
        self.start_column = self.column

        # Trata indentação no início da linha
        if self.at_line_start:
            self.handle_indentation()
            self.at_line_start = False
            if self.start != self.current:
                # Já adicionamos INDENT/DEDENT, recomeça
                self.start = self.current
                self.start_column = self.column

        c = self.advance()

        if c == "\n":
            self.add_token(TokenType.NEWLINE)
            self.line += 1
            self.column = 1
            self.at_line_start = True
            return

        if c in " \t\r":
            return  # whitespace no meio da linha

        if c == "#":
            while self.peek() != "\n" and not self.is_at_end():
                self.advance()
            return

        # Tokens de um caractere
        single = {
            "(": TokenType.LPAREN,
            ")": TokenType.RPAREN,
            "{": TokenType.LBRACE,
            "}": TokenType.RBRACE,
            "[": TokenType.LBRACKET,
            "]": TokenType.RBRACKET,
            ",": TokenType.COMMA,
            ":": TokenType.COLON,
            ";": TokenType.SEMICOLON,
            ".": TokenType.DOT,
            "+": TokenType.PLUS,
            "-": TokenType.MINUS,
            "*": TokenType.STAR,
            "/": TokenType.SLASH,
            "%": TokenType.PERCENT,
        }

        if c in single:
            self.add_token(single[c])
            return

        # Operadores de dois caracteres
        if c == "=":
            self.add_token(TokenType.EQUAL_EQUAL if self.match("=") else TokenType.EQUAL)
            return
        if c == "!":
            if self.match("="):
                self.add_token(TokenType.BANG_EQUAL)
            else:
                raise SyntaxError(f"Caractere inesperado '!' na linha {self.line}")
            return
        if c == "<":
            self.add_token(TokenType.LESS_EQUAL if self.match("=") else TokenType.LESS)
            return
        if c == ">":
            self.add_token(TokenType.GREATER_EQUAL if self.match("=") else TokenType.GREATER)
            return

        if c == '"':
            self.string()
            return

        if c.isdigit():
            self.number()
            return

        if c.isalpha() or c == "_":
            self.identifier()
            return

        raise SyntaxError(f"Caractere inesperado '{c}' na linha {self.line}")

    def tokenize(self) -> List[Token]:
        while not self.is_at_end():
            self.scan_token()

        # Fecha todos os indents restantes
        while len(self.indent_stack) > 1:
            self.indent_stack.pop()
            self.add_token(TokenType.DEDENT)

        self.add_token(TokenType.EOF)
        return self.tokens
