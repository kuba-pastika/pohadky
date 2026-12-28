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
gen('pec', 'Crackling fire in an old bread oven, cozy', 3.0)
gen('kutaleni', 'Cartoon object rolling and bouncing along a wooden floor', 2.0)
gen('zajic', 'Cartoon rabbit hopping quickly through grass, small springy boings', 2.0)
gen('pisnicka', 'Short cheerful children flute melody, happy folk tune', 3.0)
gen('medved', 'Big friendly cartoon bear growl', 2.0)
gen('liska', 'Cunning cartoon fox giggle and small yip', 2.0)
gen('ham', 'Cartoon big chomp and gulp, someone swallows in one bite', 1.5)
gen('ptaci', 'Birds chirping in a sunny forest', 3.0)
gen('kvitky', 'Gentle magical sparkle chime, picking flowers', 1.5)
gen('klepani', 'Three knocks on a wooden door', 1.5)
gen('chrapani', 'Funny loud cartoon snoring, two breaths', 3.5)
gen('nuzky', 'Scissors snipping three times', 1.5)
gen('cinknuti', 'Cups and spoons clinking at a happy family feast', 2.0)
gen('tahani', 'Cartoon people straining and heaving while pulling something heavy, rope creaking', 2.5)
gen('pes', 'Small friendly dog barking twice', 1.5)
gen('kocka', 'Cat meowing once, sweet', 1.5)
gen('mys', 'Tiny mouse squeaking', 1.5)
gen('krup', 'Big root suddenly pulled out of soil with a loud crack', 1.5)
gen('buch', 'Several people falling down on soft ground, comic thud', 1.5)
for _k, _v in json.load(open('zvuky_nove.json', encoding='utf-8')).items():
    gen(_k, _v['prompt'], float(_v['seconds']))
