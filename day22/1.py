def evolve(secret):
  secret ^= secret*64
  secret %= 16777216
  secret ^= secret//32
  secret %= 16777216
  secret ^= secret*2048
  secret %= 16777216
  return secret

secrets = []
while True:
  try:
    secrets.append(int(input().strip()))
  except EOFError:
      break

ans = 0
for idx in range(len(secrets)):
  for i in range(2000):
    secrets[idx] = evolve(secrets[idx])
  ans += secrets[idx]
print(ans)

