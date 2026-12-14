import json
import os
import sys
import urllib.request

from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

API_URL = 'https://api.everybody.codes'
ASSETS_URL = 'https://everybody.codes/assets'
CACHE_DIR = '.cache'
USER_AGENT = 'https://github.com/idealisms/everybodycodes/blob/main/get_input.py by idealisms/tony chang'


def usage():
  print(f'''Usage:
    {sys.argv[0]} <event> <quest>''')


def fetch_json(url, cookie=None):
  headers = {'User-Agent': USER_AGENT}
  if cookie:
    headers['Cookie'] = f'everybody-codes={cookie}'
  request = urllib.request.Request(url, headers=headers)
  return json.loads(urllib.request.urlopen(request).read())


def decrypt(ciphertext_hex, key):
  # AES-256-CBC: the key is the key string itself, the IV is its first 16 chars.
  key_bytes = key.encode()
  decryptor = Cipher(algorithms.AES(key_bytes), modes.CBC(key_bytes[:16])).decryptor()
  padded = decryptor.update(bytes.fromhex(ciphertext_hex)) + decryptor.finalize()
  unpadder = padding.PKCS7(128).unpadder()
  return (unpadder.update(padded) + unpadder.finalize()).decode()


def cached(path, fetch):
  # Return the JSON value stored at path, fetching and saving it on first use.
  if os.path.exists(path):
    return json.load(open(path))
  value = fetch()
  os.makedirs(os.path.dirname(path), exist_ok=True)
  with open(path, 'w') as f:
    json.dump(value, f)
  return value


def main(event, quest):
  cookie = open('SESSION_COOKIE').read().strip()
  # The seed and the encrypted notes (all three parts) never change, so fetch
  # them once; only the keys need to be re-fetched as parts unlock.
  seed = cached(f'{CACHE_DIR}/seed.json',
                lambda: fetch_json(f'{API_URL}/user/me', cookie)['seed'])
  notes = cached(f'{CACHE_DIR}/{event}/quest{int(quest):02d}.json',
                 lambda: fetch_json(f'{ASSETS_URL}/{event}/{quest}/input/{seed}.json'))
  keys = fetch_json(f'{API_URL}/event/{event}/quest/{quest}', cookie)

  os.makedirs(event, exist_ok=True)
  for part in (1, 2, 3):
    key = keys.get(f'key{part}')
    if not key:
      print(f'Part {part}: locked (no key yet), skipping')
      continue
    path = f'{event}/quest{int(quest):02d}notes{part}.txt'
    with open(path, 'w') as f:
      f.write(decrypt(notes[str(part)], key))
    print(f'Part {part}: wrote {path}')


if __name__ == '__main__':
  if len(sys.argv) != 3:
    usage()
    sys.exit(-1)

  event, quest = sys.argv[1:]

  main(event, quest)
