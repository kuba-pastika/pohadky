# Vygeneruje chybějící zvuky do sfx/ (existující soubory nepřegeneruje, nestojí kredity).
import json, os, sys, urllib.request, urllib.error
key = json.load(open(os.environ.get('ELEVEN_CONFIG', os.path.expanduser('~/.config/agent2telegram/config.json'))))['elevenlabs_api_key']
def gen(name, text, sec):
    out = f'sfx/{name}.mp3'
    if os.path.exists(out): return print(name, 'uz existuje')
    req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation',
        data=json.dumps({'text': text, 'duration_seconds': sec, 'prompt_influence': 0.5}).encode(),
        headers={'xi-api-key': key, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            open(out, 'wb').write(r.read())
            print(name, 'OK', {k: v for k, v in r.headers.items() if 'cost' in k.lower() or 'character' in k.lower()})
    except urllib.error.HTTPError as e:
        print(name, 'CHYBA', e.code, e.read().decode()[:400]); sys.exit(1)
gen('vlk', 'A single wolf howling in a quiet forest, cartoon fairy tale, friendly not scary, no music', 3.0)
gen('dvere', 'Old wooden cottage door creaking open slowly, then closing with a soft thud', 2.5)
gen('zvonec', 'Small brass hand bell ringing three times, warm and clear', 3.0)
