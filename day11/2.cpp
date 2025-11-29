#include <iostream>
#include <vector>

#define DP_LIMIT 1000

using namespace std;

int digits(long long num) {
    int ans = 0;
    while (num > 0) {
        num /= 10;
        ans++;
    }
    return ans;
}

long long pow10(int power) {
    long long ans = 1;
    while (power--) ans *= 10;
    return ans;
}

vector<vector<long long> > memo;
long long blink(long long stone, int times) {
    if (stone < DP_LIMIT && memo[stone][times] != -1) return memo[stone][times];
    if (times == 0) return 1;
    
    if (stone == 0) return memo[stone][times] = blink(1, times - 1);
    if (digits(stone)%2 == 1) {
        long long ans = blink(stone*2024, times - 1);
        if (stone < DP_LIMIT) memo[stone][times] = ans;
        return ans;
    }
    
    long long stoneLeft = stone/pow10(digits(stone)/2);
    long long stoneRight = stone - stoneLeft*pow10(digits(stone)/2);
    long long ans = blink(stoneLeft, times - 1) + blink(stoneRight, times - 1);
    if (stone < DP_LIMIT) memo[stone][times] = ans;
    return ans;
}

int main() {
    vector<long long> stones = {2, 77706, 5847, 9258441, 0, 741, 883933, 12};
    
    memo = vector<vector<long long> >(DP_LIMIT, vector<long long>(76, -1));
    long long ans = 0;
    for (auto &stone : stones) {
        ans += blink(stone, 75);
    }
    cout << ans << endl;
    return 0;
}

