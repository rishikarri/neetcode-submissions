class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        num_rows = len(board) 
        num_columns = len(board[0]) # since all rows will be the same length we can use the first one 
        seen = set()

        def dfs(cell, char_index):
            if cell[0] < 0: 
                return False
            if cell[0] >= num_rows:
                return False 
            if cell[1] < 0: 
                return False
            if cell[1] >= num_columns:
                return False
            
            if cell in seen: 
                return False
            
            if board[cell[0]][cell[1]] == word[char_index]:

                seen.add(cell)
                # print('found a matching cell', cell)
                if char_index == len(word) - 1: 
                    # print("Found the word", cell)
                    # we found the end of the word 
                    return True 

                left_cell = (cell[0], cell[1] - 1)
                right_cell = (cell[0], cell[1] + 1)
                up_cell = (cell[0] - 1, cell[1])
                down_cell = (cell[0] + 1, cell[1])
                

                found = (
                    dfs(left_cell, char_index + 1) or
                    dfs(right_cell, char_index + 1) or
                    dfs(up_cell, char_index + 1) or
                    dfs(down_cell, char_index + 1)
                )
                seen.remove(cell)
                return found
                # print('cell', cell)
                # print('surrounding cells', left_cell, right_cell, up_cell, down_cell)
            return False


        
        # plan 
        # go through each cell and dfs in all directions 
        # if we find the word, great



        for row in range(0, num_rows): 
            for column in range(0, num_columns): 
                cell = (row, column)
                # print('cell', cell)
                if dfs(cell, 0):
                    return True
        
        return False
        

        