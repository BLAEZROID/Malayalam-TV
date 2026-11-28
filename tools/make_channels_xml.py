#!/usr/bin/env python3
"""Build channels.xml (for iptv-org/epg) from the tvg-ids in a playlist.
Usage: python3 tools/make_channels_xml.py <path-to-iptv-org-epg>/sites us-top-channels.m3u channels.xml"""
import sys, re, glob, collections, html
sites, m3u, out = sys.argv[1:4]
ids = list(dict.fromkeys(re.findall(r'tvg-id="([^"]+)"', open(m3u, encoding="utf-8").read())))
by_exact, by_base = collections.defaultdict(list), collections.defaultdict(list)
rx = re.compile(r'<channel\b([^>]*)>(.*?)</channel>', re.S)
for f in glob.glob(sites + "/*/*.channels.xml"):
    for attrs, name in rx.findall(open(f, encoding="utf-8", errors="replace").read()):
        a = dict(re.findall(r'(\w+)="([^"]*)"', attrs))
        x = a.get("xmltv_id")
        if x:
            by_exact[x].append((a, name.strip())); by_base[x.split("@")[0]].append((a, name.strip()))
# Sources that worked in testing come first; tvtv.us returned 404s, so it is the last resort.
PREF = ["airtelxstream.in", "jiotv.com", "tataplay.com", "dishtv.in", "epgshare01.online", "tvpassport.com", "tvguide.com", "pluto.tv", "plex.tv", "i.mjh.nz", "tvtv.us"]
def score(e):
    s = e[0].get("site", "")
    return PREF.index(s) if s in PREF else len(PREF) - 1
lines, miss = [], []
for tid in ids:
    cands = by_exact.get(tid) or by_base.get(tid.split("@")[0])
    if not cands:
        miss.append(tid); continue
    a, name = min(cands, key=score)
    lines.append(f'  <channel site="{a["site"]}" lang="{a.get("lang", "en")}" xmltv_id="{tid}" '
                 f'site_id="{html.escape(a["site_id"], quote=True)}">{name}</channel>')
open(out, "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<channels>\n' + "\n".join(lines) + "\n</channels>\n")
print(f"guide sources for {len(lines)} of {len(ids)} channels")
print("sites:", collections.Counter(re.search(r'site="([^"]+)"', l).group(1) for l in lines).most_common())
print("no guide:", ", ".join(miss))
