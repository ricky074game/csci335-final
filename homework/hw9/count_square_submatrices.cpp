// HW9 #4 (optional) - LeetCode 1277. Count Square Submatrices with All Ones
// Constraints (LeetCode): 1 <= m, n <= 300, matrix[i][j] is 0 or 1.
//
// Professor's hint: overwrite every 1 with the size of the LARGEST all-ones square
// whose bottom-right corner is that cell. A cell with value k is the bottom-right
// corner of exactly k squares (sizes 1..k), so the answer is the sum of the table.
//   dp[i][j] = 0                                                 if matrix[i][j] == 0
//   dp[i][j] = 1                                                 if matrix[i][j] == 1 and (i == 0 or j == 0)
//   dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])     otherwise
// (a k x k square ending at (i,j) needs (k-1)-squares ending above, left and diagonal;
//  the smallest of the three limits how big the square can grow.)
// Fill order: row by row, left to right. The three cells we read (up, left, up-left)
// are all earlier in that order, so they already hold their final values.
// Time  O(m*n): constant work per cell.
// Space O(1) extra: the table is the input matrix itself (overwritten, as in the hint).
#include <vector>
#include <algorithm>
using namespace std;

class Solution {
public:
    int countSquares(vector<vector<int>>& matrix) {
        int m = matrix.size(), n = matrix[0].size();
        int total = 0;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == 1 && i > 0 && j > 0)
                    matrix[i][j] = 1 + min({matrix[i - 1][j],      // up
                                            matrix[i][j - 1],      // left
                                            matrix[i - 1][j - 1]}); // diagonal
                // zeros stay 0; ones on the top row / left column stay 1
                total += matrix[i][j];   // squares this cell "completes"
            }
        }
        return total;
    }
};
