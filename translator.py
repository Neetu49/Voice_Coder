import re

class CodeTranslator:
    def translate(self, text):
        if not text:
            return None
        
        # Basic patterns
        if "print" in text:
            # Match "print hello world" or "print the text hello world"
            match = re.search(r'print\s+(?:the\s+text\s+)?(.*)', text)
            if match:
                content = match.group(1).strip()
                return f"print('{content}')"
        
        if "set" in text and "to" in text:
            # Match "set x to 10" or "set message to hello world"
            match = re.search(r'set\s+(\w+)\s+to\s+(.*)', text)
            if match:
                var_name = match.group(1)
                value = match.group(2).strip()
                # Try to determine if it's a string or number
                if not (value.replace('.','',1).isdigit()):
                    value = f"'{value}'"
                return f"{var_name} = {value}"
        
        if "add" in text and "to" in text:
            # Match "add 5 to x"
            match = re.search(r'add\s+(.*)\s+to\s+(\w+)', text)
            if match:
                value = match.group(1).strip()
                var_name = match.group(2)
                return f"{var_name} += {value}"

        if "loop" in text or "repeat" in text:
            # Match "loop 5 times" or "repeat 5 times"
            match = re.search(r'(?:loop|repeat)\s+(\d+)\s+times', text)
            if match:
                count = match.group(1)
                return f"for i in range({count}):\n    print(f'Iteration {{i+1}}')"

        if "if" in text:
            # Match "if x is 5" -> "if x == 5:"
            match = re.search(r'if\s+(\w+)\s+(?:is|equals)\s+(.*)', text)
            if match:
                var_name = match.group(1)
                value = match.group(2).strip()
                if not (value.replace('.','',1).isdigit()):
                    value = f"'{value}'"
                return f"if {var_name} == {value}:"

        return None

if __name__ == "__main__":
    translator = CodeTranslator()
    test_cases = [
        "print hello world",
        "set total to 100",
        "loop 5 times",
        "if x is 10"
    ]
    for case in test_cases:
        print(f"Input: {case} -> Code: {translator.translate(case)}")
