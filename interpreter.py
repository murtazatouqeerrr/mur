from lexer import TokenType, Lexer
from parser import Parser, Program, VarDecl, FuncDecl, Block, IfStmt, WhileStmt, ForStmt, ReturnStmt, ExprStmt, BinOp, UnaryOp, Assignment, FuncCall, Identifier, Literal, PrintStmt, InputStmt, BreakStmt, ContinueStmt, SwitchStmt, TryStmt, ArrayLiteral, ObjectLiteral, IndexAccess, MemberAccess
import math

class ReturnValue(Exception):
    def __init__(self, value):
        self.value = value

class BreakException(Exception):
    pass

class ContinueException(Exception):
    pass

class Function:
    def __init__(self, params, body, closure):
        self.params = params
        self.body = body
        self.closure = closure

class Interpreter:
    def __init__(self):
        self.globals = {}
        self.locals = [self.globals]
        self.setup_builtins()
    
    def setup_builtins(self):
        self.globals['sqrt'] = lambda x: math.sqrt(x)
        self.globals['pow'] = lambda x, y: math.pow(x, y)
        self.globals['abs'] = lambda x: abs(x)
        self.globals['lambi'] = lambda x: len(x) if isinstance(x, (list, str, dict)) else 0
        self.globals['jodo'] = lambda *args: sum(args)
        self.globals['guna'] = lambda *args: math.prod(args) if args else 1
    
    def interpret(self, ast):
        try:
            self.execute(ast)
        except ReturnValue:
            pass
    
    def execute(self, node):
        if isinstance(node, Program):
            for stmt in node.statements:
                self.execute(stmt)
        elif isinstance(node, VarDecl):
            value = None
            if node.value:
                value = self.evaluate(node.value)
            self.locals[-1][node.name] = value
        elif isinstance(node, PrintStmt):
            value = self.evaluate(node.value)
            print(value)
        elif isinstance(node, InputStmt):
            value = input()
            self.locals[-1][node.name] = value
        elif isinstance(node, BreakStmt):
            raise BreakException()
        elif isinstance(node, ContinueStmt):
            raise ContinueException()
        elif isinstance(node, SwitchStmt):
            expr_val = self.evaluate(node.expr)
            matched = False
            for case in node.cases:
                case_val = self.evaluate(case.value)
                if expr_val == case_val:
                    matched = True
                if matched:
                    try:
                        for stmt in case.statements:
                            self.execute(stmt)
                    except BreakException:
                        break
            if not matched and node.default_case:
                for stmt in node.default_case:
                    self.execute(stmt)
        elif isinstance(node, TryStmt):
            try:
                self.execute(node.try_block)
            except Exception as e:
                if node.catch_block:
                    error_var, statements = node.catch_block
                    self.locals[-1][error_var] = str(e)
                    for stmt in statements:
                        self.execute(stmt)
        elif isinstance(node, FuncDecl):
            func = Function(node.params, node.body, self.locals[-1])
            self.locals[-1][node.name] = func
        elif isinstance(node, Block):
            for stmt in node.statements:
                self.execute(stmt)
        elif isinstance(node, IfStmt):
            if self.is_truthy(self.evaluate(node.condition)):
                self.execute(node.then_block)
            elif node.else_block:
                self.execute(node.else_block)
        elif isinstance(node, WhileStmt):
            while self.is_truthy(self.evaluate(node.condition)):
                try:
                    self.execute(node.body)
                except ContinueException:
                    continue
                except BreakException:
                    break
        elif isinstance(node, ForStmt):
            if node.init:
                self.execute(node.init)
            while node.condition is None or self.is_truthy(self.evaluate(node.condition)):
                try:
                    self.execute(node.body)
                except ContinueException:
                    pass
                except BreakException:
                    break
                if node.update:
                    self.evaluate(node.update)
        elif isinstance(node, ReturnStmt):
            value = None
            if node.value:
                value = self.evaluate(node.value)
            raise ReturnValue(value)
        elif isinstance(node, ExprStmt):
            self.evaluate(node.expr)
    
    def evaluate(self, node):
        if isinstance(node, Literal):
            return node.value
        elif isinstance(node, ArrayLiteral):
            return [self.evaluate(elem) for elem in node.elements]
        elif isinstance(node, ObjectLiteral):
            obj = {}
            for key, value in node.properties:
                obj[key] = self.evaluate(value)
            return obj
        elif isinstance(node, IndexAccess):
            obj = self.evaluate(node.obj)
            index = self.evaluate(node.index)
            return obj[index]
        elif isinstance(node, MemberAccess):
            obj = self.evaluate(node.obj)
            if isinstance(obj, dict):
                return obj.get(node.member)
            elif isinstance(obj, str):
                if node.member == 'length':
                    return len(obj)
                elif node.member == 'toUpperCase':
                    return lambda: obj.upper()
                elif node.member == 'toLowerCase':
                    return lambda: obj.lower()
            elif isinstance(obj, list):
                if node.member == 'length':
                    return len(obj)
            return None
        elif isinstance(node, Identifier):
            return self.get_variable(node.name)
        elif isinstance(node, BinOp):
            left = self.evaluate(node.left)
            right = self.evaluate(node.right)
            
            if node.op == TokenType.PLUS:
                return left + right
            elif node.op == TokenType.MINUS:
                return left - right
            elif node.op == TokenType.MUL:
                return left * right
            elif node.op == TokenType.DIV:
                if right == 0:
                    raise Exception("Division by zero")
                return left / right
            elif node.op == TokenType.MOD:
                return left % right
            elif node.op == TokenType.EQ:
                return left == right
            elif node.op == TokenType.NEQ:
                return left != right
            elif node.op == TokenType.LT:
                return left < right
            elif node.op == TokenType.GT:
                return left > right
            elif node.op == TokenType.LTE:
                return left <= right
            elif node.op == TokenType.GTE:
                return left >= right
            elif node.op == TokenType.AND:
                return self.is_truthy(left) and self.is_truthy(right)
            elif node.op == TokenType.OR:
                return self.is_truthy(left) or self.is_truthy(right)
        elif isinstance(node, UnaryOp):
            operand = self.evaluate(node.operand)
            if node.op == TokenType.NOT:
                return not self.is_truthy(operand)
            elif node.op == TokenType.MINUS:
                return -operand
        elif isinstance(node, Assignment):
            value = self.evaluate(node.value)
            self.set_variable(node.name, value)
            return value
        elif isinstance(node, FuncCall):
            func = self.get_variable(node.name)
            args = [self.evaluate(arg) for arg in node.args]
            
            if callable(func):
                return func(*args)
            
            if not isinstance(func, Function):
                raise Exception(f"{node.name} is not a function")
            
            if len(args) != len(func.params):
                raise Exception(f"Expected {len(func.params)} arguments, got {len(args)}")
            
            new_scope = {}
            for param, arg in zip(func.params, args):
                new_scope[param] = arg
            
            self.locals.append(new_scope)
            try:
                self.execute(Block(func.body))
                result = None
            except ReturnValue as ret:
                result = ret.value
            finally:
                self.locals.pop()
            
            return result
        
        return None
    
    def get_variable(self, name):
        for scope in reversed(self.locals):
            if name in scope:
                return scope[name]
        raise Exception(f"Undefined variable: {name}")
    
    def set_variable(self, name, value):
        for scope in reversed(self.locals):
            if name in scope:
                scope[name] = value
                return
        self.locals[-1][name] = value
    
    def is_truthy(self, value):
        if value is None or value is False:
            return False
        if value == 0 or value == "":
            return False
        return True

def run(code):
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()
    interpreter = Interpreter()
    interpreter.interpret(ast)
