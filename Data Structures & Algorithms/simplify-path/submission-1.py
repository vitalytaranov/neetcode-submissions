class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        curr = ""

        for char in path:
            if char == "/":
                if curr == "..":
                    curr = ""
                    if stack:
                        stack.pop()
                elif curr == ".":
                    curr = ""
                elif len(curr) > 0:
                    stack.append(curr)
                    curr = ""
            else:
                curr += char
        if len(curr) > 0:
            if curr == "..":
                if stack:
                    stack.pop()
                    
            elif curr != ".":
                stack.append(curr)

        return "/" + "/".join(stack) if stack else "/"
