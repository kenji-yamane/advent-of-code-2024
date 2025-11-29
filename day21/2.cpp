#include <iostream>
#include <string>
#include <vector>
#include <map>
#include <utility>
#include <csignal>
#include <algorithm>

using namespace std;

map<char, pair<int, int> > invertMatrix(vector<vector<char> > mat) {
    map<char, pair<int, int> > ans;
    for (int i = 0; i < mat.size(); i++) {
        for (int j = 0; j < mat[0].size(); j++) {
            ans[mat[i][j]] = pair<int, int>(i, j);
        }
    }
    return ans;
}
vector<vector<char> > numericKeypad = {
    {'7', '8', '9'},
    {'4', '5', '6'},
    {'1', '2', '3'},
    {'X', '0', 'A'}
};
vector<vector<char> > directionalKeypad = {
    {'X', '^', 'A'},
    {'<', 'v', '>'}
};
map<string, map<int, char> > directionToButton = {
    {"row", {{-1, '^'}, {1, 'v'}}},
    {"column", {{-1, '<'}, {1, '>'}}},
};
map<char, pair<int, int> > numericPositions = invertMatrix(numericKeypad),
    directionalPositions = invertMatrix(directionalKeypad);
map<string, map<char, pair<int, int> > > positions = {
    {"numeric", numericPositions},
    {"directional", directionalPositions},
};
map<string, vector<vector<char> > > keypad = {
    {"numeric", numericKeypad},
    {"directional", directionalKeypad},
};

map<char, int> memoIdx = {
    {'A', 0}, {'<', 1}, {'>', 2}, {'^', 3}, {'v', 4}
};
vector<vector<vector<vector<long long> > > > memo;
long long shortestButtons(char prev, char el, int times, string keys, int depth) {
    if (memo[memoIdx[prev]][memoIdx[el]][times][depth] != -1) {
        return memo[memoIdx[prev]][memoIdx[el]][times][depth];
    }
    if (depth == 26) return times;
    pair<int, int> diff(positions[keys][el].first - positions[keys][prev].first,
        positions[keys][el].second - positions[keys][prev].second);

    vector<vector<string> > moves;
    if (diff.first == 0 and diff.second == 0) raise(SIGINT);
    else if (diff.first == 0) moves.push_back(vector<string>{"column"});
    else if (diff.second == 0) moves.push_back(vector<string>{"row"});
    else if (keypad[keys][positions[keys][prev].first][positions[keys][el].second] == 'X') {
        moves.push_back(vector<string>{"row", "column"});
    } else if (keypad[keys][positions[keys][el].first][positions[keys][prev].second] == 'X') {
        moves.push_back(vector<string>{"column", "row"});
    } else {
        moves.push_back(vector<string>{"row", "column"});
        moves.push_back(vector<string>{"column", "row"});
    }
    vector<long long> answers;
    map<string, int> directionToTimes = {{"row", diff.first}, {"column", diff.second}};
    for (auto &directions : moves) {
        vector<char> buttons = {'A'};
        vector<int> buttonsTimes = {0};
        for (auto &direction : directions) {
            int buttonTimes = directionToTimes[direction];
            buttons.push_back(directionToButton[direction][buttonTimes/abs(buttonTimes)]);
            buttonsTimes.push_back(abs(buttonTimes));
        }
        buttons.push_back('A');
        buttonsTimes.push_back(times);
        answers.push_back(0);
        for (int i = 1; i < buttons.size(); i++) {
            answers.back() += shortestButtons(buttons[i - 1], buttons[i],
                buttonsTimes[i], "directional", depth + 1);
        }
    }
    long long minAns = *min_element(answers.begin(), answers.end());
    return memo[memoIdx[prev]][memoIdx[el]][times][depth] = minAns;
}

int main() {
    vector<string> codes = {
        "973A",
        "836A",
        "780A",
        "985A",
        "413A"
    };
    
    long long ans = 0;
    memo = vector<vector<vector<vector<long long> > > >(5,
        vector<vector<vector<long long> > >(5,
            vector<vector<long long> >(5,
                vector<long long>(27, -1)
            )
        )
    );
    for (auto &code : codes) {
        int codeInt = (code[0] - '0')*100 + (code[1] - '0')*10 + (code[2] - '0');
        string moves = "A" + code;
        long long buttons = 0;
        for (int i = 1; i < moves.size(); i++) {
            buttons += shortestButtons(moves[i - 1], moves[i], 1, "numeric", 0);
        }
        cout << codeInt << " " << buttons << endl;
        ans += buttons*codeInt;
    }
    cout << ans << endl;

    return 0;
}

