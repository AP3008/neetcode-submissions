class Solution:
    def decodeString(self, s: str) -> str:
        # We keep on pushing elements onto a stack until we see a closing bracket. Once we see a closing bracket we know that we have a substring that we need to loop over. 
        # At that point we pop until we see a opening bracket. Now the chars before it will only be the numbers, so we can pop until we see, our first non digit. At this point we have k = number of times we need to multiply the string within the brackets, and we append that onto the stack * k. We can repeat this process for nested chars, as we have essentially expanded that loop into a simpler form of just chars, and following brackets can be treated the same way. We do this until there are no chars left in s. We join the list we created and return it.   
        stack = []
        for i in range(len(s)):
            if s[i] != "]":
                stack.append(s[i])
            else:
                substr = ""
                while stack[-1] != "[":
                    substr = stack.pop() + substr
                stack.pop()
                k = ""
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k
                stack.append(int(k) * substr)
        return "".join(stack)