class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        result = set()

        left_remove = 0
        right_remove = 0

        for ch in s:
            if ch == '(':
                left_remove += 1
            elif ch == ')':
                if left_remove > 0:
                    left_remove -= 1
                else:
                    right_remove += 1

        def dfs(index, open_count, left_remove, right_remove, path):
            if index == len(s):
                if left_remove == 0 and right_remove == 0 and open_count == 0:
                    result.add(''.join(path))
                return

            ch = s[index]

            if ch == '(':
                if left_remove > 0:
                    dfs(index + 1, open_count, left_remove - 1, right_remove, path)

                path.append(ch)
                dfs(index + 1, open_count + 1, left_remove, right_remove, path)
                path.pop()

            elif ch == ')':
                if right_remove > 0:
                    dfs(index + 1, open_count, left_remove, right_remove - 1, path)

                if open_count > 0:
                    path.append(ch)
                    dfs(index + 1, open_count - 1, left_remove, right_remove, path)
                    path.pop()

            else:
                path.append(ch)
                dfs(index + 1, open_count, left_remove, right_remove, path)
                path.pop()

        dfs(0, 0, left_remove, right_remove, [])

        return list(result)
