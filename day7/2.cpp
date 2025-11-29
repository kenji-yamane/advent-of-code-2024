#include <iostream>
#include <vector>
#include <sstream>

using namespace std;

int digits(int x) {
	int ans = 0;
	while (x > 0) x /= 10, ans++;
	return ans;
}

int pow10(int x) {
	int ans = 1;
	while (x--) ans *= 10;
	return ans;
}

long long concatenate(long long a, int b) {
	return a*pow10(digits(b)) + b;
}

bool is_possible(long long query, vector<int> &numbers, long long result, int idx) {
	if (idx == numbers.size()) return result == query;
	if (result > query) return false;

	if (is_possible(query, numbers, result + numbers[idx], idx + 1)) return true;
	if (is_possible(query, numbers, result*numbers[idx], idx + 1)) return true;
	if (is_possible(query, numbers, concatenate(result, numbers[idx]), idx + 1)) return true;
	return false;
}

int main() {
	long long ans = 0;
	string line;
    while (getline(cin, line)) {
        stringstream ss(line);
        long long query;
		char colon;
        ss >> query >> colon;

        int num;
    	vector<int> numbers;
        while (ss >> num) numbers.push_back(num);

		if (is_possible(query, numbers, numbers[0], 1)) ans += query;
	}
	cout << ans << endl;

	return 0;
}

