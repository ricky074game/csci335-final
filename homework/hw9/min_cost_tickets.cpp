// HW9 #5 (optional) - LeetCode 983. Minimum Cost For Tickets
// Constraints (LeetCode): 1 <= days.length <= 365, 1 <= days[i] <= 365, days strictly
// increasing, costs.length == 3 (1-day, 7-day, 30-day pass), 1 <= costs[i] <= 1000.
//
// dp[d] = cheapest way to cover every travel day in 1..d   (d = 0..lastDay)
//   dp[0] = 0                                                   (base case: nothing to cover)
//   dp[d] = dp[d-1]                     if d is NOT a travel day (no need to buy anything)
//   dp[d] = min( dp[d-1]          + costs[0],    // a 1-day  pass covering day d
//                dp[max(0,d-7)]   + costs[1],    // a 7-day  pass covering days d-6..d
//                dp[max(0,d-30)]  + costs[2] )   // a 30-day pass covering days d-29..d
//                                       if d IS a travel day
// (think of the LAST pass bought: it ends on day d and covers the last 1/7/30 days;
//  everything before it must be covered as cheaply as possible.)
// Fill order: d = 1, 2, ..., lastDay. Each dp[d] reads only smaller indices.
// Time  O(W + N) where W = last travel day <= 365 and N = days.size(): O(1) per day.
// Space O(W): the table dp[0..W] (W <= 365, so effectively constant).
#include <vector>
#include <algorithm>
using namespace std;

class Solution {
public:
    int mincostTickets(vector<int>& days, vector<int>& costs) {
        int last = days.back();
        vector<bool> travel(last + 1, false);
        for (int d : days) travel[d] = true;

        vector<int> dp(last + 1, 0);           // dp[0] = 0
        for (int d = 1; d <= last; d++) {
            if (!travel[d]) {                   // no trip today: same cost as yesterday
                dp[d] = dp[d - 1];
                continue;
            }
            dp[d] = min({ dp[d - 1] + costs[0],
                          dp[max(0, d - 7)] + costs[1],
                          dp[max(0, d - 30)] + costs[2] });
        }
        return dp[last];
    }
};
