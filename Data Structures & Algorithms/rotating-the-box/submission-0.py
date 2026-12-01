class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        #This solution uses in memory transformation with 0(1) space and O(n . m) time complexity
        
        #Assigning cols and rows variables
        ROWS = len(boxGrid)
        COLS = len(boxGrid[0])

        #Iterating through box first time
        for r in range(ROWS):
            #Pointer to start on end of row
            i = COLS - 1

            for c in reversed(range(COLS)):
                #If Stone
                if boxGrid[r][c] == "#":
                    boxGrid[r][c], boxGrid[r][i] = boxGrid[r][i],boxGrid[r][c]
                    i -= 1
                #if Obstacle
                elif boxGrid[r][c] == "*":
                     i = c - 1


        res = []

        for c in range(COLS):
            col = []                           
            for r in reversed(range(ROWS)):
                col.append(boxGrid[r][c])
            res.append(col)
        return res
