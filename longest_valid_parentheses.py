class Solution:
    def longestValidParentheses(self, s):
        stack = [-1]
        longest = 0

        for i, ch in enumerate(s):
            if ch == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    longest = max(longest, i - stack[-1])

        return longest


def main():
    s = input("Enter parentheses string: ").strip()

    solver = Solution()
    print(solver.longestValidParentheses(s))


if __name__ == "__main__":
    main()