// HW9 #1 - LeetCode 118. Pascal's Triangle
// Constraints (LeetCode): 1 <= numRows <= 30.
//
// DP table: row i (0-indexed) has i+1 entries.
//   T[i][0] = T[i][i] = 1                          (base cases: the two edges)
//   T[i][j] = T[i-1][j-1] + T[i-1][j]  for 0<j<i    (sum of the two numbers above)
// Fill order: row by row, top to bottom. Row i only reads row i-1, which is
// already finished, so every value we need exists when we need it.
// Time  O(numRows^2): one O(1) addition per entry, 1+2+...+numRows = numRows(numRows+1)/2 entries.
// Space O(numRows^2): that is the size of the output itself (no extra memory).
#include <vector>
using namespace std;

class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> T(numRows);
        for (int i = 0; i < numRows; i++) {
            T[i].assign(i + 1, 1);                  // both ends (and everything, for now) = 1
            for (int j = 1; j < i; j++)             // interior entries only
                T[i][j] = T[i - 1][j - 1] + T[i - 1][j];
        }
        return T;
    }
};
