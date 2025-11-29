class Trie:
  def __init__(self, val):
    self.val = val
    self.children = {}

def add_prefix(trie, prefix):
  curr = trie
  for el in prefix:
    if el not in curr.children:
      curr.children[el] = Trie(el)
    curr = curr.children[el]
  if 'end' not in curr.children:
    curr.children['end'] = Trie('end')

def traverse_tree(trie, design, ini, memo):
  curr = trie
  while ini < len(design) and design[ini] in curr.children:
    curr = curr.children[design[ini]]
    ini += 1
    if 'end' in curr.children:
      memo[ini] = True

def possible_design(trie, design):
  memo = [False]*(len(design) + 1)
  memo[0] = True
  for i in range(len(design)):
    if memo[i]:
      traverse_tree(trie, design, i, memo)
  return memo[-1]

trie = Trie('root')
prefixes = input().strip()
prefixes = prefixes.split(', ')
for prefix in prefixes:
  add_prefix(trie, prefix)
_ = input()

designs = []
while True:
    try:
      designs.append(list(input().strip()))
    except EOFError:
        break
ans = 0
for design in designs:
  if possible_design(trie, design):
    ans += 1
print(ans)

