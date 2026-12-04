import json
from tools import extract_skills, analyze, resources, schedule

def run_agent(text,role,days,hours,use_ai=False,completed=()):
    steps=[]
    skills=extract_skills(text); steps.append('Extract skills — completed')
    matched,missing,score=analyze(skills,role); steps.append('Compare role requirements — completed')
    remaining=[s for s in missing if s not in completed]; plan=schedule(remaining,days,hours)
    links=resources(remaining); steps.append('Find learning resources — completed')
    advice=''; mode='Rule-based planning (offline fallback)'
    if use_ai and remaining:
        try:
            import ollama
            client=ollama.Client(host='http://127.0.0.1:11434',timeout=45)
            response=client.chat(model='qwen3:4b',think=False,messages=[{'role':'system','content':'You are a career planning agent. Return JSON only with order (array of supplied skills in recommended learning order) and advice (one short project suggestion). Never add skills.'},{'role':'user','content':json.dumps({'role':role,'skills':remaining,'hours':days*hours})}],format='json',options={'num_ctx':2048,'num_predict':180,'temperature':0},keep_alive=0)
            obj=json.loads(response.message.content); order=obj['order']
            if not isinstance(order,list) or len(order)!=len(remaining) or set(order)!=set(remaining):raise ValueError('Invalid skill ordering')
            plan=schedule(order,days,hours); advice=str(obj.get('advice',''))[:600]; mode='Local AI planning'; steps.append('Qwen3 selected learning order — completed')
        except Exception as e:steps.append('AI unavailable; deterministic fallback used: '+type(e).__name__)
    steps.append('Allocate study hours — completed')
    return dict(matched=matched,missing=missing,score=score,plan=plan,links=links,steps=steps,mode=mode,advice=advice)
