#!/usr/bin/env python3
import operator, math

ops={"+":operator.add,"-":operator.sub,"*":operator.mul,"/":operator.truediv,"^":operator.pow}

def calc_expr(expr:str):
    try:
        expr=expr.replace("^","**")
        allowed={k:getattr(math,k) for k in dir(math) if not k.startswith("_")}
        allowed.update({"abs":abs,"round":round})
        return eval(expr,{"__builtins__":{}},allowed)
    except Exception as e:
        return f"Error: {e}"

def interactive():
    print("Simple Calculator — type 'quit' to exit.")
    while True:
        expr=input("calc> ").strip()
        if expr.lower() in ("quit","exit"): break
        if not expr: continue
        print(calc_expr(expr))

if __name__=="__main__": interactive()