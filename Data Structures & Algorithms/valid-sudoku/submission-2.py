class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for rows in board:
            memory=set()
            for num in rows:
                if num ==".":
                    continue
                if num in memory:
                    return False
                memory.add(num)

        for c in range(9):
            memory=set()
            for r in range(9):
                num=board[r][c]
                if num == ".":
                    continue
                if num in memory:
                    return False
                memory.add(num)
        memory={}
        for row in range(9):
            index_r= row//3
            for column in range(9):
                index_c=column//3
                num= board[row][column]
                box=(index_r, index_c)
                if num == ".":
                    continue
                if box not in memory:
                    memory[box]=set()
                if num in memory.get(box, []):
                    return False
                memory[box].add(num)


        

            




        return True



            
        