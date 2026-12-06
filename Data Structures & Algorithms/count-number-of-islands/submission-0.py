class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        def is_valid(i:int,j:int,m:int,n:int):
            if i<0 or i>=m or j<0 or j>=n:
                return False
            return True
        
        def dfs(grid,m,n,i,j,visited):
            visited[i][j] = True
            x= [-1,1,0,0]
            y= [0,0,-1,1]
            for k in range(len(x)):
                row = i + x[k]
                col = j + y[k]
                if is_valid(row,col,m,n) and visited[row][col] == False and grid[row][col] == "1":
                    dfs(grid,m,n,row,col,visited)
            return
        m = len(grid)
        n = len(grid[0])
        res = 0
        visited = [[False for i in range(n)] for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if visited[i][j] == False and grid[i][j] == '1':
                    dfs(grid,m,n,i,j,visited)
                    res+=1
        return res


        