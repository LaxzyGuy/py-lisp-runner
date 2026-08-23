def tokenize(chars):
    return chars.replace('(', ' ( ').replace(')', ' ) ').split()

def parse(tokens):
    if len(tokens) == 0:
        raise SyntaxError("Unexpected EOF")
    token = tokens.pop(0)
    if token == '(':
        L = []
        while tokens[0] != ')':
            L.append(parse(tokens))
        tokens.pop(0) # pop off ')'
        return L
    elif token == ')':
        raise SyntaxError("Unexpected )")
    else:
        return atom(token)

def atom(token):
    try: return int(token)
    except ValueError:
        try: return float(token)
        except ValueError:
            return str(token)

def eval_expr(x, env):
    if isinstance(x, str):
        return env.get(x)
    elif not isinstance(x, list):
        return x
    op, *args = x
    if op == '+':
        return sum(eval_expr(arg, env) for arg in args)
    elif op == '*':
        val = 1
        for arg in args:
            val *= eval_expr(arg, env)
        return val
    return None

def main():
    global_env = {'+': sum}
    code = "(+ 2 3 5)"
    tokens = tokenize(code)
    ast = parse(tokens)
    print(f"Lisp Code: {code} -> Evaluated Result: {eval_expr(ast, global_env)}")

if __name__ == "__main__":
    main()
