class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        

        for rows in board:
            memory=set()
            for num in rows: #this one checks if there are duplicates in the row
                if num ==".":
                    continue
                if num in memory:
                    return False
                memory.add(num)
        
        #now i need to like check if the whole column is valid so i would need to look at the [i, row][0] [irow][1].... the second one the space goes till 9 both go till 9 check the 0th number, 1st, 2nd third thats what the second [] is for

        for c in range(9):
            memory = set()
            for r in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                if val in memory:
                    return False
                memory.add(val)
        #now i need to figure out the 3 by 3 boxes.
        #what i just did below will only get me the very first box though how do i move boxes? I h
        
        for i in range(0, 7, 3):
            start_r=i
            for c in range(0, 7, 3):
                start_c=c
                memory=set()
                for r in range(start_r, start_r+3):
                    for c in range(start_c, start_c+3):
                        num=board[r][c]
                        if num == ".":
                            continue
                        if num in memory:
                            return False
                        memory.add(num)

        return True


        # for r in range(0, 3):
        #     memory = set()
        #     for c in raneg(3, 6):
        #         num=board[r][c]
        #         if num == ".":
        #             continue
        #         if num in memory:
        #             return False
        #         memory.add(num)

            

