#include <iostream>
#include <vector>

#define MARKET_SIZE 2000

using namespace std;

int evolve(int secret) {
  long long longSecret = secret;
  longSecret ^= longSecret*64;
  longSecret %= 16777216;
  longSecret ^= longSecret/32;
  longSecret %= 16777216;
  longSecret ^= longSecret*2048;
  longSecret %= 16777216;
  return longSecret;
}

int main() {
  string line;
  vector<int> secrets;
  while (getline(cin, line)) {
    secrets.push_back(atoi(line.c_str()));
  }
  
  vector<vector<int> > market(secrets.size(), vector<int>());
  vector<vector<int> > changes(secrets.size(), vector<int>());
  for (int i = 0; i < secrets.size(); i++) {
    int secret = secrets[i];
    for (int j = 0; j < MARKET_SIZE; j++) {
      secret = evolve(secret);
      market[i].push_back(secret%10);
    }
    changes[i].push_back(market[i][0] - secrets[i]%10);
    for (int j = 1; j < MARKET_SIZE; j++) {
      changes[i].push_back(market[i][j] - market[i][j - 1]);
    }
  }

  auto memo = vector<vector<vector<vector<vector<int> > > > >(19,
    vector<vector<vector<vector<int> > > >(19,
      vector<vector<vector<int> > >(19,
        vector<vector<int> >(19,
          vector<int>(secrets.size(), -1)
        )
      )
    )
  );
  for (int i = 0; i < secrets.size(); i++) {
    for (int j = 3; j < MARKET_SIZE; j++) {
      vector<int> key = {
        changes[i][j - 3], changes[i][j - 2], changes[i][j - 1], changes[i][j]
      };
      for (int k = 0; k < key.size(); k++) key[k] = (key[k] + 19)%19;
      if (memo[key[0]][key[1]][key[2]][key[3]][i] == -1) {
        memo[key[0]][key[1]][key[2]][key[3]][i] = market[i][j];
      }
    }
  }

  auto profit = vector<vector<vector<vector<int> > > >(19,
    vector<vector<vector<int> > >(19,
      vector<vector<int> >(19,
        vector<int>(19, 0)
      )
    )
  );
  for (int i = 0; i < 19; i++) {
    for (int j = 0; j < 19; j++) {
      for (int k = 0; k < 19; k++) {
        for (int l = 0; l < 19; l++) {
          for (int m = 0; m < secrets.size(); m++) {
            if (memo[i][j][k][l][m] != -1) profit[i][j][k][l] += memo[i][j][k][l][m];
          }
        }
      }
    }
  }
  int ans = 0;
  for (int i = 0; i < 19; i++) {
    for (int j = 0; j < 19; j++) {
      for (int k = 0; k < 19; k++) {
        for (int l = 0; l < 19; l++) {
          ans = max(ans, profit[i][j][k][l]);
        }
      }
    }
  }
  cout << ans << endl;
  
  return 0;
}

