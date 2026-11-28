# Malayalam-TV

64 Malayalam channels (tested working), with a TV guide (EPG) for the channels that have one.

- Playlist: https://blaezroid.github.io/Malayalam-TV/malayalam-channels.m3u
- Guide: https://blaezroid.github.io/TV-Guide/guide.xml.gz (combined English + Malayalam guide, refreshed every 6 hours)

The guide is downloaded every 12 hours by a GitHub Action using [iptv-org/epg](https://github.com/iptv-org/epg),
for the channels listed in `channels.xml`. Small local cable channels have no guide source.
Streams come from [iptv-org/iptv](https://github.com/iptv-org/iptv) and can stop working at any time.
