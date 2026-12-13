"""Most viral videos of a niche from RadarHit (https://radarhit.com/en).

Usage: RADAR_KEY=rdr_... python best_videos.py fitness
"""
import json, os, sys, urllib.parse, urllib.request

key = os.environ["RADAR_KEY"]
niche = sys.argv[1] if len(sys.argv) > 1 else ""
q = urllib.parse.urlencode({"niche": niche, "platforms": "tt,ig,yt", "period": "week", "limit": 10})
req = urllib.request.Request(f"https://radarhit.com/api/v1/videos/best?{q}",
                             headers={"Authorization": f"Bearer {key}"})
data = json.load(urllib.request.urlopen(req, timeout=60))
print(json.dumps(data, ensure_ascii=False, indent=2)[:4000])
