#!/usr/bin/env python3
"""Calculator with parser (supports variables, functions). Zero dependencies."""
import math

class Calculator:
    def __init__(self):
        self.vars = {"pi": math.pi, "e": math.e}
        self.funcs = {"sin": math.sin, "cos": math.cos, "tan": math.tan,
                      "sqrt": math.sqrt, "abs": abs, "log": math.log,
                      "exp": math.exp, "floor": math.floor, "ceil": math.ceil}

    def evaluate(self, expr):
        self.tokens = self._tokenize(expr); self.pos = 0
        result = self._assignment()
        return result

    def _tokenize(self, expr):
        tokens = []; i = 0
        while i < len(expr):
            if expr[i].isspace(): i += 1; continue
            if expr[i].isdigit() or (expr[i] == '.' and i+1 < len(expr) and expr[i+1].isdigit()):
                j = i
                while j < len(expr) and (expr[j].isdigit() or expr[j] == '.'): j += 1
                if j < len(expr) and expr[j] in 'eE':
                    j += 1
                    if j < len(expr) and expr[j] in '+-': j += 1
                    while j < len(expr) and expr[j].isdigit(): j += 1
                tokens.append(("NUM", float(expr[i:j]))); i = j
            elif expr[i].isalpha() or expr[i] == '_':
                j = i
                while j < len(expr) and (expr[j].isalnum() or expr[j] == '_'): j += 1
                tokens.append(("ID", expr[i:j])); i = j
            elif expr[i:i+2] in ('**',): tokens.append(("OP", expr[i:i+2])); i += 2
            else: tokens.append(("OP", expr[i])); i += 1
        return tokens

    def _peek(self): return self.tokens[self.pos] if self.pos < len(self.tokens) else None
    def _consume(self): t = self.tokens[self.pos]; self.pos += 1; return t

    def _assignment(self):
        if self.pos + 1 < len(self.tokens) and self.tokens[self.pos][0] == "ID" and self.tokens[self.pos+1] == ("OP","="):
            name = self._consume()[1]; self._consume()
            val = self._expr(); self.vars[name] = val; return val
        return self._expr()

    def _expr(self):
        left = self._term()
        while self._peek() and self._peek()[1] in "+-":
            op = self._consume()[1]; right = self._term()
            left = left + right if op == "+" else left - right
        return left

    def _term(self):
        left = self._power()
        while self._peek() and self._peek()[1] in "*/%":
            op = self._consume()[1]; right = self._power()
            if op == "*": left *= right
            elif op == "/": left /= right
            else: left %= right
        return left

    def _power(self):
        base = self._unary()
        if self._peek() and self._peek()[1] == "**":
            self._consume(); exp = self._power(); return base ** exp
        return base

    def _unary(self):
        if self._peek() and self._peek()[1] == "-":
            self._consume(); return -self._unary()
        if self._peek() and self._peek()[1] == "+":
            self._consume(); return self._unary()
        return self._atom()

    def _atom(self):
        t = self._peek()
        if t and t[0] == "NUM": self._consume(); return t[1]
        if t and t[0] == "ID":
            name = self._consume()[1]
            if self._peek() and self._peek()[1] == "(":
                self._consume(); arg = self._expr()
                assert self._peek()[1] == ")"; self._consume()
                return self.funcs[name](arg)
            return self.vars[name]
        if t and t[1] == "(":
            self._consume(); val = self._expr()
            assert self._peek()[1] == ")"; self._consume()
            return val
        raise ValueError(f"Unexpected token: {t}")

def calc(expr): return Calculator().evaluate(expr)

if __name__ == "__main__":
    import sys
    c = Calculator()
    for line in (sys.argv[1:] or ["2 + 3 * 4"]):
        print(f"{line} = {c.evaluate(line)}")
