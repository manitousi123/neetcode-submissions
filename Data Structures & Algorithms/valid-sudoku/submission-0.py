class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        squares = collections.defaultdict(set) #key =(r /3, c/3)

        for r in range(9):
            for c in range(9):
                curr = board[r][c]
                if board[r][c] == ".":
                    continue
                if (curr in rows[r] or
                    curr in cols[c] or
                    curr in squares[(r // 3, c // 3)] ):
                    return False
                cols[c].add(curr)
                rows[r].add(curr)
                squares[((r // 3, c// 3))].add(curr)
        return True
