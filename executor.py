import sys
import io

class CodeExecutor:
    def __init__(self):
        self.namespace = {}

    def execute(self, code):
        if not code:
            return "No code to execute."
        
        print(f"Executing:\n{code}")
        
        # Redirect stdout to capture output
        old_stdout = sys.stdout
        redirected_output = io.StringIO()
        sys.stdout = redirected_output
        
        try:
            exec(code, self.namespace)
            result = redirected_output.getvalue()
            return result if result else "Code executed successfully (no output)."
        except Exception as e:
            return f"Error during execution: {e}"
        finally:
            sys.stdout = old_stdout

if __name__ == "__main__":
    executor = CodeExecutor()
    print(executor.execute("print('Hello from executor')"))
    print(executor.execute("x = 10\nprint(x * 2)"))
