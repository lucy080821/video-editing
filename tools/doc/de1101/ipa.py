"""Lấy phiên âm UK từ Cambridge Dictionary cho các từ đơn trong questions.json -> ipa.json (nguồn: dictionary.cambridge.org)"""
import json, re, time, subprocess, os, sys
d = json.load(open('questions.json', encoding='utf-8'))['q']
cache = json.load(open('ipa.json')) if os.path.exists('ipa.json') else {}
words = []
for q in d.values():
    for v in q['vocab']:
        w = v[0].strip()
        if w and ' ' not in w and w.lower() not in cache and w.lower() not in words: words.append(w.lower())
for w in words:
    h = subprocess.run(['curl','-s','-m','25','-A','Mozilla/5.0',f'https://dictionary.cambridge.org/dictionary/english/{w}'], capture_output=True, text=True).stdout
    m = re.findall(r'class="uk dpron-i.*?<span class="ipa dipa[^"]*">(.*?)</span>', h, re.S)
    cache[w] = re.sub('<.*?>','',m[0]) if m else None
    print(w, cache[w]); time.sleep(0.8)
json.dump(cache, open('ipa.json','w'), ensure_ascii=False, indent=1)
