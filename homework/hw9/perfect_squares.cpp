// HW9 #2 - LeetCode 279. Perfect Squares
// Constraints (LeetCode): 1 <= n <= 10^4.
//
// dp[i] = the least number of perfect squares that sum to i.
// Recurrence: the LAST square we use is some j*j <= i; what is left (i - j*j)
// must itself be written with as few squares as possible (optimal substructure):
//   dp[0] = 0                                              (base case: 0 needs no squares)
//   dp[i] = 1 + min{ dp[i - j*j] : j >= 1, j*j <= i }      for i >= 1
// Fill order: i = 1, 2, ..., n. Every dp[i - j*j] has a smaller index (j >= 1),
// so it is already filled when we compute dp[i].
// Time  O(n * sqrt(n)): for each of the n values of i we try at most sqrt(i) squares.
// Space O(n): the 1D table dp[0..n].
#include <vector>
#include <climits>
using namespace std;

class Solution {
public:
    int numSquares(int n) {
        vector<int> dp(n + 1, INT_MAX);
        dp[0] = 0;
        for (int i = 1; i <= n; i++)
            for (int j = 1; j * j <= i; j++)
                if (dp[i - j * j] + 1 < dp[i])
                    dp[i] = dp[i - j * j] + 1;   // use square j*j last
        return dp[n];
    }
};
