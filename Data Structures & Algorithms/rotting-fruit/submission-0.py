class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        def is_valid(i,j,m,n):
            if i <0 or i>=m or j <0 or j>=n:
                return False
            return True
        m = len(grid)
        n = len(grid[0])
        time = 0
        r_queue = []
        fresh_count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    r_queue.append([i,j])
                    grid[i][j] = -2
                elif grid[i][j] == 1:
                    fresh_count+=1
        
        while r_queue and fresh_count>0:
            time +=1
            s = len(r_queue)
            x = [-1,1,0,0]
            y= [0,0,-1,1]
            while s:
                s-=1
                node = r_queue.pop(0)
                for k in range(len(x)):
                    row = node[0]+ x[k]
                    col = node[1]+ y[k]
                    if is_valid(row,col,m,n) and grid[row][col] == 1:
                        fresh_count-=1
                        r_queue.append([row,col])
                        grid[row][col] = -2
        if not fresh_count:
            return time
        else:
            return -1





        