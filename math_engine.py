import random
import sympy as sp

class MathEngine:
    def __init__(self):
        self.x = sp.Symbol('x')

    def gen_basic(self, subtype="all"):
        ops = {'addition': '+', 'subtraction': '-', 'multiplication': '*', 'division': '/'}
        op_char = ops[subtype] if subtype in ops else random.choice(['+', '-', '*', '/'])
        a, b = random.randint(1, 20), random.randint(1, 20)
        if op_char == '/': a = a * b 
        
        question = f"{a} {op_char} {b}"
        answer = str(int(eval(f"{a}{op_char}{b}")))
        # Hint logic for basic math
        hint = f"Try rounding the numbers or using the built-in calculator!"
        return question, answer, hint

    def gen_algebra(self, order=1):
        coeffs = [random.randint(1, 5) for _ in range(int(order) + 1)]
        poly = sum(c * self.x**i for i, c in enumerate(coeffs[::-1]))
        question = f"Simplify/Identify polynomial of order {order}: {poly}"
        # Hint logic for algebra
        hint = f"Remember: the 'order' is the highest exponent (power) of x."
        return question, str(poly), hint

    def gen_calculus(self, subtype="first_der"):
        f = random.randint(1, 5)*self.x**2 + random.randint(1, 10)*self.x + random.randint(1, 5)
        if subtype == "first_der":
            return f"d/dx of ({f})", str(sp.diff(f, self.x)), "Power Rule: Multiply by the exponent and subtract 1 from it."
        if subtype == "second_der":
            return f"d2/dx2 of ({f})", str(sp.diff(f, self.x, 2)), "Take the derivative of the first derivative."
        return f"Integral of ({f})", str(sp.integrate(f, self.x)), "Reverse Power Rule: Add 1 to the exponent and divide by the new number."

def run_quiz():
    engine = MathEngine()
    print("\n--- MATH CHALLENGE ---")
    print("1: Basic | 2: Algebra | 3: Calculus | 4: Combined")
    mode = input("Select Setting (1-4): ")
    size = int(input("Quiz Size (10-30): "))
    
    questions = []
    # Logic to populate questions with hints
    for _ in range(size):
        if mode == "1": questions.append(engine.gen_basic())
        elif mode == "2": questions.append(engine.gen_algebra())
        elif mode == "3": questions.append(engine.gen_calculus())
        else: questions.append(random.choice([engine.gen_basic(), engine.gen_algebra(), engine.gen_calculus()]))

    score = 0
    for q, a, h in questions:
        print(f"\nQuestion: {q}")
        print("(Type 'hint' if you are stuck!)")
        
        user_ans = input("Answer: ").strip().lower()
        
        # Hint logic implementation
        if user_ans == "hint":
            print(f"~HINT~: {h}")
            user_ans = input("Now try the answer again: ").strip().lower()

        if user_ans == a.strip().lower():
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect! The correct answer was: {a}")

    print(f"\n--- FINAL SCORE: {score}/{size} ({(score/size)*100}%) ---")

if __name__ == "__main__":
    run_quiz()
