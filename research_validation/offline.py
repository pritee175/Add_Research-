"""Build a standalone, explicitly stored-prediction fallback; no fabricated outputs."""
import json
import sys
from .data import ROOT


def main():
    sys.path.insert(0,str(ROOT/'baselines'))
    import web_demo
    data=web_demo.summary_payload();data['availability']['live_text']=False;data['availability']['live_video']=False
    data['availability']['video_missing']=['offline fallback: no live inference']
    ads={i:dict(web_demo.ad_payload(i),has_video=False) for i in web_demo.ADS}
    data['test_ads']=[ads[a['id']] for a in data['test_ads']]
    payload=json.dumps(dict(summary=data,ads=ads),ensure_ascii=True).replace('</','<\\/')
    adapter='<script>const OFFLINE='+payload+";window.fetch=async u=>({json:async()=>String(u).startsWith('/api/summary')?OFFLINE.summary:String(u).startsWith('/api/ad?')?OFFLINE.ads[new URLSearchParams(String(u).split('?')[1]).get('id')]:{error:'Offline fallback has no live inference'}});</script>"
    html=(ROOT/'baselines/web/index.html').read_text(encoding='utf-8').replace('<script>',adapter+'\n<script>',1)
    html=html.replace('<main>','<main><p class="warn">Offline fallback: stored predictions and verified tables only. No videos or live inference are included.</p>',1)
    out=ROOT/'research_audit/offline_demo.html';out.write_text(html,encoding='utf-8');print(out)


if __name__=='__main__':main()
