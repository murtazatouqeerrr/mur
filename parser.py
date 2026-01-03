from lexer import TokenType

class ASTNode:
    pass

class Program(ASTNode):
    def __init__(self, statements):
        self.statements = statements

class VarDecl(ASTNode):
    def __init__(self, name, value=None, var_type=None):
        self.name = name
        self.value = value
        self.var_type = var_type  # 'string', 'int', or None

class FuncDecl(ASTNode):
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body

class Block(ASTNode):
    def __init__(self, statements):
        self.statements = statements

class IfStmt(ASTNode):
    def __init__(self, condition, then_block, else_block=None):
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block

class WhileStmt(ASTNode):
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class ForStmt(ASTNode):
    def __init__(self, init, condition, update, body):
        self.init = init
        self.condition = condition
        self.update = update
        self.body = body

class ReturnStmt(ASTNode):
    def __init__(self, value=None):
        self.value = value

class PrintStmt(ASTNode):
    def __init__(self, value):
        self.value = value

class InputStmt(ASTNode):
    def __init__(self, name):
        self.name = name

class BreakStmt(ASTNode):
    pass

class ContinueStmt(ASTNode):
    pass

class SwitchStmt(ASTNode):
    def __init__(self, expr, cases, default_case=None):
        self.expr = expr
        self.cases = cases
        self.default_case = default_case

class CaseStmt(ASTNode):
    def __init__(self, value, statements):
        self.value = value
        self.statements = statements

class TryStmt(ASTNode):
    def __init__(self, try_block, catch_block=None):
        self.try_block = try_block
        self.catch_block = catch_block

class ArrayLiteral(ASTNode):
    def __init__(self, elements):
        self.elements = elements

class ObjectLiteral(ASTNode):
    def __init__(self, properties):
        self.properties = properties  # list of (key, value) tuples

class IndexAccess(ASTNode):
    def __init__(self, obj, index):
        self.obj = obj
        self.index = index

class MemberAccess(ASTNode):
    def __init__(self, obj, member):
        self.obj = obj
        self.member = member

class ExprStmt(ASTNode):
    def __init__(self, expr):
        self.expr = expr

class BinOp(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class UnaryOp(ASTNode):
    def __init__(self, op, operand):
        self.op = op
        self.operand = operand

class Assignment(ASTNode):
    def __init__(self, name, value):
        self.name = name
        self.value = value

class FuncCall(ASTNode):
    def __init__(self, name, args):
        self.name = name
        self.args = args

class Identifier(ASTNode):
    def __init__(self, name):
        self.name = name

class Literal(ASTNode):
    def __init__(self, value):
        self.value = value

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
    
    def error(self, msg):
        token = self.current()
        raise Exception(f"Parse error at line {token.line}, col {token.col}: {msg}")
    
    def current(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else self.tokens[-1]
    
    def peek(self, offset=1):
        pos = self.pos + offset
        return self.tokens[pos] if pos < len(self.tokens) else self.tokens[-1]
    
    def advance(self):
        self.pos += 1
    
    def expect(self, token_type):
        if self.current().type != token_type:
            self.error(f"Expected {token_type}, got {self.current().type}")
        token = self.current()
        self.advance()
        return token
    
    def match(self, *token_types):
        if self.current().type in token_types:
            self.advance()
            return True
        return False
    
    def parse(self):
        statements = []
        while self.current().type != TokenType.EOF:
            stmt = self.statement()
            if stmt:
                statements.append(stmt)
        return Program(statements)
    
    def statement(self):
        if self.current().type == TokenType.VAR:
            return self.var_declaration()
        elif self.current().type == TokenType.LIKHO_BHAI:
            return self.likho_bhai_declaration()
        elif self.current().type == TokenType.DIGIT_BHAI:
            return self.digit_bhai_declaration()
        elif self.current().type == TokenType.DIKHAO_BHAI:
            return self.dikhao_bhai_print()
        elif self.current().type == TokenType.SUNAO_BHAI:
            return self.sunao_bhai_input()
        elif self.current().type == TokenType.FUNCTION or self.current().type == TokenType.KAAM:
            return self.function_declaration()
        elif self.current().type in (TokenType.IF, TokenType.AGAR):
            return self.if_statement()
        elif self.current().type in (TokenType.WHILE, TokenType.JAB_TAK):
            return self.while_statement()
        elif self.current().type in (TokenType.FOR, TokenType.KE_LIYE):
            return self.for_statement()
        elif self.current().type in (TokenType.RETURN, TokenType.WAPAS):
            return self.return_statement()
        elif self.current().type == TokenType.BREAK:
            self.advance()
            self.consume_semicolon()
            return BreakStmt()
        elif self.current().type == TokenType.CONTINUE:
            self.advance()
            self.consume_semicolon()
            return ContinueStmt()
        elif self.current().type == TokenType.SWITCH:
            return self.switch_statement()
        elif self.current().type == TokenType.TRY:
            return self.try_statement()
        elif self.current().type == TokenType.LBRACE:
            return self.block()
        else:
            return self.expression_statement()
    
    def var_declaration(self):
        self.expect(TokenType.VAR)
        name = self.expect(TokenType.IDENTIFIER).value
        value = None
        if self.match(TokenType.ASSIGN):
            value = self.expression()
        self.consume_semicolon()
        return VarDecl(name, value)
    
    def likho_bhai_declaration(self):
        self.expect(TokenType.LIKHO_BHAI)
        name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.ASSIGN)
        value = self.expression()
        self.consume_semicolon()
        return VarDecl(name, value, 'string')
    
    def digit_bhai_declaration(self):
        self.expect(TokenType.DIGIT_BHAI)
        name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.ASSIGN)
        value = self.expression()
        self.consume_semicolon()
        return VarDecl(name, value, 'int')
    
    def dikhao_bhai_print(self):
        self.expect(TokenType.DIKHAO_BHAI)
        value = self.expression()
        self.consume_semicolon()
        return PrintStmt(value)
    
    def sunao_bhai_input(self):
        self.expect(TokenType.SUNAO_BHAI)
        name = self.expect(TokenType.IDENTIFIER).value
        self.consume_semicolon()
        return InputStmt(name)
    
    def switch_statement(self):
        self.expect(TokenType.SWITCH)
        self.expect(TokenType.LPAREN)
        expr = self.expression()
        self.expect(TokenType.RPAREN)
        self.expect(TokenType.LBRACE)
        
        cases = []
        default_case = None
        
        while self.current().type != TokenType.RBRACE:
            if self.current().type == TokenType.CASE:
                self.advance()
                value = self.expression()
                self.expect(TokenType.COLON)
                statements = []
                while self.current().type not in (TokenType.CASE, TokenType.DEFAULT, TokenType.RBRACE):
                    statements.append(self.statement())
                cases.append(CaseStmt(value, statements))
            elif self.current().type == TokenType.DEFAULT:
                self.advance()
                self.expect(TokenType.COLON)
                statements = []
                while self.current().type not in (TokenType.CASE, TokenType.DEFAULT, TokenType.RBRACE):
                    statements.append(self.statement())
                default_case = statements
            else:
                break
        
        self.expect(TokenType.RBRACE)
        return SwitchStmt(expr, cases, default_case)
    
    def try_statement(self):
        self.expect(TokenType.TRY)
        self.expect(TokenType.LBRACE)
        try_block = self.block_statements()
        self.expect(TokenType.RBRACE)
        
        catch_block = None
        if self.current().type == TokenType.CATCH:
            self.advance()
            self.expect(TokenType.LPAREN)
            error_var = self.expect(TokenType.IDENTIFIER).value
            self.expect(TokenType.RPAREN)
            self.expect(TokenType.LBRACE)
            catch_block = (error_var, self.block_statements())
            self.expect(TokenType.RBRACE)
        
        return TryStmt(Block(try_block), catch_block)
    
    def function_declaration(self):
        if self.current().type == TokenType.KAAM:
            self.advance()
        else:
            self.expect(TokenType.FUNCTION)
        name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.LPAREN)
        params = []
        if self.current().type != TokenType.RPAREN:
            params.append(self.expect(TokenType.IDENTIFIER).value)
            while self.match(TokenType.COMMA):
                params.append(self.expect(TokenType.IDENTIFIER).value)
        self.expect(TokenType.RPAREN)
        self.expect(TokenType.LBRACE)
        body = self.block_statements()
        self.expect(TokenType.RBRACE)
        return FuncDecl(name, params, body)
    
    def if_statement(self):
        if self.current().type == TokenType.AGAR:
            self.advance()
        else:
            self.expect(TokenType.IF)
        self.expect(TokenType.LPAREN)
        condition = self.expression()
        self.expect(TokenType.RPAREN)
        then_block = self.statement()
        else_block = None
        if self.current().type in (TokenType.ELSE, TokenType.WARNA):
            self.advance()
            else_block = self.statement()
        return IfStmt(condition, then_block, else_block)
    
    def while_statement(self):
        if self.current().type == TokenType.JAB_TAK:
            self.advance()
        else:
            self.expect(TokenType.WHILE)
        self.expect(TokenType.LPAREN)
        condition = self.expression()
        self.expect(TokenType.RPAREN)
        body = self.statement()
        return WhileStmt(condition, body)
    
    def for_statement(self):
        if self.current().type == TokenType.KE_LIYE:
            self.advance()
        else:
            self.expect(TokenType.FOR)
        self.expect(TokenType.LPAREN)
        init = None
        if self.current().type == TokenType.VAR:
            init = self.var_declaration()
        elif self.current().type == TokenType.DIGIT_BHAI:
            init = self.digit_bhai_declaration()
        elif self.current().type == TokenType.LIKHO_BHAI:
            init = self.likho_bhai_declaration()
        elif self.current().type != TokenType.SEMICOLON:
            init = self.expression()
            self.expect(TokenType.SEMICOLON)
        else:
            self.expect(TokenType.SEMICOLON)
        
        condition = None
        if self.current().type != TokenType.SEMICOLON:
            condition = self.expression()
        self.expect(TokenType.SEMICOLON)
        
        update = None
        if self.current().type != TokenType.RPAREN:
            update = self.expression()
        self.expect(TokenType.RPAREN)
        
        body = self.statement()
        return ForStmt(init, condition, update, body)
    
    def return_statement(self):
        if self.current().type == TokenType.WAPAS:
            self.advance()
        else:
            self.expect(TokenType.RETURN)
        value = None
        if self.current().type != TokenType.SEMICOLON and self.current().type != TokenType.RBRACE:
            value = self.expression()
        self.consume_semicolon()
        return ReturnStmt(value)
    
    def block(self):
        self.expect(TokenType.LBRACE)
        statements = self.block_statements()
        self.expect(TokenType.RBRACE)
        return Block(statements)
    
    def block_statements(self):
        statements = []
        while self.current().type != TokenType.RBRACE and self.current().type != TokenType.EOF:
            stmt = self.statement()
            if stmt:
                statements.append(stmt)
        return statements
    
    def expression_statement(self):
        expr = self.expression()
        self.consume_semicolon()
        return ExprStmt(expr)
    
    def consume_semicolon(self):
        if self.current().type == TokenType.SEMICOLON:
            self.advance()
    
    def expression(self):
        return self.assignment()
    
    def assignment(self):
        expr = self.logical_or()
        if self.current().type == TokenType.ASSIGN:
            if not isinstance(expr, Identifier):
                self.error("Invalid assignment target")
            self.advance()
            value = self.assignment()
            return Assignment(expr.name, value)
        return expr
    
    def logical_or(self):
        expr = self.logical_and()
        while self.current().type == TokenType.OR:
            op = self.current().type
            self.advance()
            right = self.logical_and()
            expr = BinOp(expr, op, right)
        return expr
    
    def logical_and(self):
        expr = self.equality()
        while self.current().type == TokenType.AND:
            op = self.current().type
            self.advance()
            right = self.equality()
            expr = BinOp(expr, op, right)
        return expr
    
    def equality(self):
        expr = self.comparison()
        while self.current().type in (TokenType.EQ, TokenType.NEQ):
            op = self.current().type
            self.advance()
            right = self.comparison()
            expr = BinOp(expr, op, right)
        return expr
    
    def comparison(self):
        expr = self.additive()
        while self.current().type in (TokenType.LT, TokenType.GT, TokenType.LTE, TokenType.GTE):
            op = self.current().type
            self.advance()
            right = self.additive()
            expr = BinOp(expr, op, right)
        return expr
    
    def additive(self):
        expr = self.multiplicative()
        while self.current().type in (TokenType.PLUS, TokenType.MINUS):
            op = self.current().type
            self.advance()
            right = self.multiplicative()
            expr = BinOp(expr, op, right)
        return expr
    
    def multiplicative(self):
        expr = self.unary()
        while self.current().type in (TokenType.MUL, TokenType.DIV, TokenType.MOD):
            op = self.current().type
            self.advance()
            right = self.unary()
            expr = BinOp(expr, op, right)
        return expr
    
    def unary(self):
        if self.current().type in (TokenType.NOT, TokenType.MINUS):
            op = self.current().type
            self.advance()
            expr = self.unary()
            return UnaryOp(op, expr)
        return self.postfix()
    
    def postfix(self):
        expr = self.primary()
        while True:
            if self.current().type == TokenType.LPAREN:
                self.advance()
                args = []
                if self.current().type != TokenType.RPAREN:
                    args.append(self.expression())
                    while self.match(TokenType.COMMA):
                        args.append(self.expression())
                self.expect(TokenType.RPAREN)
                if not isinstance(expr, Identifier):
                    self.error("Can only call functions")
                expr = FuncCall(expr.name, args)
            elif self.current().type == TokenType.LBRACKET:
                self.advance()
                index = self.expression()
                self.expect(TokenType.RBRACKET)
                expr = IndexAccess(expr, index)
            elif self.current().type == TokenType.DOT:
                self.advance()
                member = self.expect(TokenType.IDENTIFIER).value
                expr = MemberAccess(expr, member)
            else:
                break
        return expr
    
    def primary(self):
        if self.current().type == TokenType.NUMBER:
            value = self.current().value
            self.advance()
            return Literal(value)
        elif self.current().type == TokenType.STRING:
            value = self.current().value
            self.advance()
            return Literal(value)
        elif self.current().type == TokenType.TRUE:
            self.advance()
            return Literal(True)
        elif self.current().type == TokenType.FALSE:
            self.advance()
            return Literal(False)
        elif self.current().type == TokenType.NULL:
            self.advance()
            return Literal(None)
        elif self.current().type == TokenType.LBRACKET:
            return self.array_literal()
        elif self.current().type == TokenType.LBRACE:
            return self.object_literal()
        elif self.current().type == TokenType.IDENTIFIER:
            name = self.current().value
            self.advance()
            return Identifier(name)
        elif self.current().type == TokenType.LPAREN:
            self.advance()
            expr = self.expression()
            self.expect(TokenType.RPAREN)
            return expr
        else:
            self.error(f"Unexpected token: {self.current().type}")
    
    def array_literal(self):
        self.expect(TokenType.LBRACKET)
        elements = []
        if self.current().type != TokenType.RBRACKET:
            elements.append(self.expression())
            while self.match(TokenType.COMMA):
                elements.append(self.expression())
        self.expect(TokenType.RBRACKET)
        return ArrayLiteral(elements)
    
    def object_literal(self):
        self.expect(TokenType.LBRACE)
        properties = []
        if self.current().type != TokenType.RBRACE:
            key = self.expect(TokenType.IDENTIFIER).value
            self.expect(TokenType.COLON)
            value = self.expression()
            properties.append((key, value))
            while self.match(TokenType.COMMA):
                key = self.expect(TokenType.IDENTIFIER).value
                self.expect(TokenType.COLON)
                value = self.expression()
                properties.append((key, value))
        self.expect(TokenType.RBRACE)
        return ObjectLiteral(properties)
