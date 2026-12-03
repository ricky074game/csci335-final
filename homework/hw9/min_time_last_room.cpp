// HW9 #3 (BONUS, not required) - LeetCode 3341. Find Minimum Time to Reach Last Room I
// Constraints (LeetCode): 2 <= n, m <= 50, 0 <= moveTime[i][j] <= 10^9.
// You start in room (0,0) at time 0; moving to an adjacent room (up/down/left/right)
// takes exactly 1 second, and you may only START moving into room (r,c) at a time
// t >= moveTime[r][c]. Return the earliest arrival time at (n-1, m-1).
//
// NOT dynamic programming: moves go in all 4 directions, so "best time to reach a room"
// depends on neighbors that can depend back on it (cycles) - there is no fixed order in
// which to fill a table. It is a single-source shortest-path problem -> Dijkstra.
//   arrival at neighbor (r,c) when we stand at a room at time t:  max(t, moveTime[r][c]) + 1
// This is >= t+1 (never goes back in time) and non-decreasing in t (arriving earlier is
// never worse), which is exactly what Dijkstra's greedy "finalize the smallest" needs.
// Time  O(V log V) with V = n*m rooms (each room has <= 4 edges, so E <= 4V).
// Space O(V): dist table + priority queue.
#include <vector>
#include <queue>
#include <tuple>
#include <climits>
#include <functional>
using namespace std;

class Solution {
public:
    int minTimeToReach(vector<vector<int>>& moveTime) {
        int n = moveTime.size(), m = moveTime[0].size();
        vector<vector<long long>> dist(n, vector<long long>(m, LLONG_MAX));
        // min priority queue of (time, row, col)
        priority_queue<tuple<long long,int,int>, vector<tuple<long long,int,int>>,
                       greater<tuple<long long,int,int>>> pq;
        dist[0][0] = 0;
        pq.push({0, 0, 0});
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        while (!pq.empty()) {
            auto [t, r, c] = pq.top();
            pq.pop();
            if (t > dist[r][c]) continue;              // stale entry (lazy deletion)
            if (r == n - 1 && c == m - 1) return (int)t; // first time popped = final
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
                long long nt = max(t, (long long)moveTime[nr][nc]) + 1; // wait, then move
                if (nt < dist[nr][nc]) {
                    dist[nr][nc] = nt;
                    pq.push({nt, nr, nc});
                }
            }
        }
        return (int)dist[n - 1][m - 1]; // not reached: the grid is connected
    }
};
