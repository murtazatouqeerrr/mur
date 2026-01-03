import re
from enum import Enum

class TokenType(Enum):
    # Literals
    NUMBER = "NUMBER"
    STRING = "STRING"
    TRUE = "TRUE"
    FALSE = "FALSE"
    NULL = "NULL"
    
    # Identifiers and keywords
    IDENTIFIER = "IDENTIFIER"
    VAR = "VAR"
    LIKHO_BHAI = "LIKHO_BHAI"
    DIGIT_BHAI = "DIGIT_BHAI"
    DIKHAO_BHAI = "DIKHAO_BHAI"
    FUNCTION = "FUNCTION"
    RETURN = "RETURN"
    IF = "IF"
    ELSE = "ELSE"
    FOR = "FOR"
    WHILE = "WHILE"
    
    # Operators
    PLUS = "PLUS"
    MINUS = "MINUS"
    MUL = "MUL"
    DIV = "DIV"
    MOD = "MOD"
    ASSIGN = "ASSIGN"
    EQ = "EQ"
    NEQ = "NEQ"
    LT = "LT"
    GT = "GT"
    LTE = "LTE"
    GTE = "GTE"
    AND = "AND"
    OR = "OR"
    NOT = "NOT"
    
    # Delimiters
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"
    LBRACE = "LBRACE"
    RBRACE = "RBRACE"
    LBRACKET = "LBRACKET"
    RBRACKET = "RBRACKET"
    SEMICOLON = "SEMICOLON"
    COMMA = "COMMA"
    COLON = "COLON"
    DOT = "DOT"
    
    # Hindi keywords
    AGAR = "AGAR"
    WARNA = "WARNA"
    JAB_TAK = "JAB_TAK"
    KE_LIYE = "KE_LIYE"
    WAPAS = "WAPAS"
    KAAM = "KAAM"
    SUNAO_BHAI = "SUNAO_BHAI"
    BREAK = "BREAK"
    CONTINUE = "CONTINUE"
    SWITCH = "SWITCH"
    CASE = "CASE"
    DEFAULT = "DEFAULT"
    TRY = "TRY"
    CATCH = "CATCH"
    
    EOF = "EOF"

class Token:
    def __init__(self, type, value, line=1, col=1):
        self.type = type
        self.value = value
        self.line = line
        self.col = col
    
    def __repr__(self):
        return f"Token({self.type}, {self.value})"

class Lexer:
    KEYWORDS = {
        'var': TokenType.VAR,
        'likho bhai': TokenType.LIKHO_BHAI,
        'digit bhai': TokenType.DIGIT_BHAI,
        'dikhao bhai': TokenType.DIKHAO_BHAI,
        'sunao bhai': TokenType.SUNAO_BHAI,
        'function': TokenType.FUNCTION,
        'kaam': TokenType.KAAM,
        'return': TokenType.RETURN,
        'wapas': TokenType.WAPAS,
        'if': TokenType.IF,
        'agar': TokenType.AGAR,
        'else': TokenType.ELSE,
        'warna': TokenType.WARNA,
        'for': TokenType.FOR,
        'ke liye': TokenType.KE_LIYE,
        'while': TokenType.WHILE,
        'jab tak': TokenType.JAB_TAK,
        'break': TokenType.BREAK,
        'continue': TokenType.CONTINUE,
        'switch': TokenType.SWITCH,
        'case': TokenType.CASE,
        'default': TokenType.DEFAULT,
        'try': TokenType.TRY,
        'catch': TokenType.CATCH,
        'true': TokenType.TRUE,
        'false': TokenType.FALSE,
        'null': TokenType.NULL,
    }
    
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.line = 1
        self.col = 1
    
    def error(self, msg):
        raise Exception(f"Lexer error at line {self.line}, col {self.col}: {msg}")
    
    def peek(self, offset=0):
        pos = self.pos + offset
        return self.text[pos] if pos < len(self.text) else None
    
    def advance(self):
        if self.pos < len(self.text):
            if self.text[self.pos] == '\n':
                self.line += 1
                self.col = 1
            else:
                self.col += 1
            self.pos += 1
    
    def skip_whitespace(self):
        while self.pos < len(self.text) and self.text[self.pos].isspace():
            self.advance()
    
    def skip_comment(self):
        if self.peek() == '/' and self.peek(1) == '/':
            while self.pos < len(self.text) and self.text[self.pos] != '\n':
                self.advance()
    
    def read_number(self):
        num = ""
        while self.pos < len(self.text) and (self.text[self.pos].isdigit() or self.text[self.pos] == '.'):
            num += self.text[self.pos]
            self.advance()
        return float(num) if '.' in num else int(num)
    
    def read_string(self, quote):
        self.advance()  # Skip opening quote
        s = ""
        while self.pos < len(self.text) and self.text[self.pos] != quote:
            if self.text[self.pos] == '\\':
                self.advance()
                if self.pos < len(self.text):
                    s += self.text[self.pos]
                    self.advance()
            else:
                s += self.text[self.pos]
                self.advance()
        if self.pos >= len(self.text):
            self.error("Unterminated string")
        self.advance()  # Skip closing quote
        return s
    
    def read_identifier(self):
        ident = ""
        while self.pos < len(self.text) and (self.text[self.pos].isalnum() or self.text[self.pos] == '_'):
            ident += self.text[self.pos]
            self.advance()
        
        # Check for multi-word keywords
        if ident in ('likho', 'digit', 'dikhao', 'sunao', 'ke', 'jab', 'warna'):
            start_pos = self.pos
            self.skip_whitespace()
            if self.pos < len(self.text) and self.text[self.pos].isalpha():
                second_word = ""
                while self.pos < len(self.text) and (self.text[self.pos].isalnum() or self.text[self.pos] == '_'):
                    second_word += self.text[self.pos]
                    self.advance()
                
                if ident in ('likho', 'digit', 'dikhao', 'sunao') and second_word == 'bhai':
                    ident = f"{ident} {second_word}"
                elif ident == 'ke' and second_word == 'liye':
                    ident = f"{ident} {second_word}"
                elif ident == 'jab' and second_word == 'tak':
                    ident = f"{ident} {second_word}"
                else:
                    self.pos = start_pos
        
        return ident
    
    def tokenize(self):
        tokens = []
        
        while self.pos < len(self.text):
            self.skip_whitespace()
            
            if self.pos >= len(self.text):
                break
            
            if self.peek() == '/' and self.peek(1) == '/':
                self.skip_comment()
                continue
            
            ch = self.text[self.pos]
            
            if ch.isdigit():
                tokens.append(Token(TokenType.NUMBER, self.read_number(), self.line, self.col))
            elif ch in ('"', "'"):
                tokens.append(Token(TokenType.STRING, self.read_string(ch), self.line, self.col))
            elif ch.isalpha() or ch == '_':
                ident = self.read_identifier()
                token_type = self.KEYWORDS.get(ident, TokenType.IDENTIFIER)
                tokens.append(Token(token_type, ident, self.line, self.col))
            elif ch == '+':
                tokens.append(Token(TokenType.PLUS, '+', self.line, self.col))
                self.advance()
            elif ch == '-':
                tokens.append(Token(TokenType.MINUS, '-', self.line, self.col))
                self.advance()
            elif ch == '*':
                tokens.append(Token(TokenType.MUL, '*', self.line, self.col))
                self.advance()
            elif ch == '/':
                tokens.append(Token(TokenType.DIV, '/', self.line, self.col))
                self.advance()
            elif ch == '%':
                tokens.append(Token(TokenType.MOD, '%', self.line, self.col))
                self.advance()
            elif ch == '=':
                if self.peek(1) == '=':
                    tokens.append(Token(TokenType.EQ, '==', self.line, self.col))
                    self.advance()
                    self.advance()
                else:
                    tokens.append(Token(TokenType.ASSIGN, '=', self.line, self.col))
                    self.advance()
            elif ch == '!':
                if self.peek(1) == '=':
                    tokens.append(Token(TokenType.NEQ, '!=', self.line, self.col))
                    self.advance()
                    self.advance()
                else:
                    tokens.append(Token(TokenType.NOT, '!', self.line, self.col))
                    self.advance()
            elif ch == '<':
                if self.peek(1) == '=':
                    tokens.append(Token(TokenType.LTE, '<=', self.line, self.col))
                    self.advance()
                    self.advance()
                else:
                    tokens.append(Token(TokenType.LT, '<', self.line, self.col))
                    self.advance()
            elif ch == '>':
                if self.peek(1) == '=':
                    tokens.append(Token(TokenType.GTE, '>=', self.line, self.col))
                    self.advance()
                    self.advance()
                else:
                    tokens.append(Token(TokenType.GT, '>', self.line, self.col))
                    self.advance()
            elif ch == '&' and self.peek(1) == '&':
                tokens.append(Token(TokenType.AND, '&&', self.line, self.col))
                self.advance()
                self.advance()
            elif ch == '|' and self.peek(1) == '|':
                tokens.append(Token(TokenType.OR, '||', self.line, self.col))
                self.advance()
                self.advance()
            elif ch == '(':
                tokens.append(Token(TokenType.LPAREN, '(', self.line, self.col))
                self.advance()
            elif ch == ')':
                tokens.append(Token(TokenType.RPAREN, ')', self.line, self.col))
                self.advance()
            elif ch == '{':
                tokens.append(Token(TokenType.LBRACE, '{', self.line, self.col))
                self.advance()
            elif ch == '}':
                tokens.append(Token(TokenType.RBRACE, '}', self.line, self.col))
                self.advance()
            elif ch == '[':
                tokens.append(Token(TokenType.LBRACKET, '[', self.line, self.col))
                self.advance()
            elif ch == ']':
                tokens.append(Token(TokenType.RBRACKET, ']', self.line, self.col))
                self.advance()
            elif ch == ';':
                tokens.append(Token(TokenType.SEMICOLON, ';', self.line, self.col))
                self.advance()
            elif ch == ',':
                tokens.append(Token(TokenType.COMMA, ',', self.line, self.col))
                self.advance()
            elif ch == ':':
                tokens.append(Token(TokenType.COLON, ':', self.line, self.col))
                self.advance()
            elif ch == '.':
                tokens.append(Token(TokenType.DOT, '.', self.line, self.col))
                self.advance()
            else:
                self.error(f"Unexpected character: {ch}")
        
        tokens.append(Token(TokenType.EOF, None, self.line, self.col))
        return tokens
