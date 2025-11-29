#include <iostream>
#include <set>
#include <vector>

using namespace std;

set<set<int> > invite(vector<vector<int> > &graph, set<set<int> > &parties, set<int> &computers) {
  set<set<int> > newParties;
  for (auto &computer : computers) {
    for (auto &party : parties) {
      bool connected = true;
      for (auto &partyGoer : party) if (not graph[partyGoer][computer]) {
        connected = false;
        break;
      }
      if (connected) {
        set<int> newParty(party.begin(), party.end());
        newParty.insert(computer);
        newParties.insert(newParty);
      }
    }
  }
  return newParties;
}

int main() {
  set<set<int> > parties;
  set<int> computers;
  int azLen = 'z' - 'a' + 1;
  vector<vector<int> > graph(azLen*azLen, vector<int>(azLen*azLen, false));

  string line;
  while (getline(cin, line)) {
    int u = (line[0] - 'a')*azLen + (line[1] - 'a'),
      v = (line[3] - 'a')*azLen + (line[4] - 'a');
    computers.insert(u);
    computers.insert(v);
    graph[u][v] = true;
    graph[v][u] = true;
    parties.insert(set<int>{u, v});
  }
  while (true) {
    parties = invite(graph, parties, computers);
    If (parties.size() == 1) break;
  }
  for (auto &party : parties) {
    for (auto &computer : party) {
      string id = {computer/azLen + 'a', computer%azLen + 'a'};
      if (computer == *party.rbegin()) cout << id << endl;
      else cout << id << ",";
    }
  }
  return 0;
}

