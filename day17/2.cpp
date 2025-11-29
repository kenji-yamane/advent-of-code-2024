#include <iostream>
#include <vector>

using namespace std;

long long search(vector<int> &program, int idx, long long num) {
    if (idx == -1) return num;
    long long answer = -1;
    for (int i = 0; i < 8; i++) {
        long long candidate = num*8 + i;
        long long c = (candidate >> (i^1));
        long long b = (i^4^1^c);
        if (b%8 == program[idx]) {
            answer = search(program, idx - 1, candidate);
        }
        if (answer > 0) return answer;
    }
    return answer;
}

int main() {
    vector<int> program = {2,4,1,1,7,5,1,4,0,3,4,5,5,5,3,0};
    
    long long answer = search(program, program.size() - 1, 0);
    if (answer == -1) {
        cout << "not found" << endl;
    } else {
        cout << answer << endl;
    }

    return 0;
}

