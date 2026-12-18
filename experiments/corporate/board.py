import json
from pathlib import Path
from engine import direction as d
rows=[
('wall','Stocks fall at the opening bell','How does news reach the street?','paper/street/read the morning selloff|bell/exchange/swing a clapper|radio/cab/turn up the volume|ticker/lobby/follow falling quotes|crowd/subway/check phones','The headline travels with the reader while Wall Street stays visible','Newspaper over the crosswalk','A yellow cab passes office workers','sunlit limestone and glass','Look down left over the paper'),
('boardroom','Sales rise while profit falls','Did growth help the bottom line?','paired bars/boardroom/point to the falling profit|boxes/warehouse/fill racks|receipts/shop/add rising costs|ledger/desk/subtract expenses|water tank/plant/show outflow','Two measures diverge on the same wall while executives watch','Financial report on a conference table','Two executives follow the presentation','cool skyline through glass','Extend a hand toward profit'),
('bank','A bank branch closes early','Why has the line stopped?','closed sign/bank door/notice the closure|key/office/lock the drawer|clock/branch exterior/check the time|barrier/entrance/redirect visitors|ticket/kiosk/stop dispensing numbers','A closed window explains why people are waiting','Rope and brass posts','Clients queue as a teller looks on','warm light through tall windows','Hold a phone to the ear'),
('port','A shipment is still suspended at sunset','Has the cargo landed?','container/port/watch the hoist|manifest/customs/check the seal|truck/gate/stop at barrier|radio/control room/call the captain|anchor/bay/drop anchor','Suspension cables and daylight under the load establish the status','Painted safety stripe and quay rail','Dock crew watch the lift','sunset reflecting on harbor water','Tilt head and look up at cargo'),
('audit','Two invoices carry the same number','Was a bill submitted twice?','invoice pair/audit desk/compare matching numbers|stamp/mailroom/check postmarks|email/laptop/search sent items|folder/archive/pull duplicate files|scanner/copy room/watch repeated pages','The matching IDs fit side by side, without implying wrongdoing','Two statements under a task lamp','The office has emptied','blue city lights after hours','Lean toward the desk with lens lowered')]
script={'lines':[dict(id=r[0],text=r[1]) for r in rows]}
turns=d.draft(script,[r[0] for r in rows])
for t,(fn,story,q,opts,why,fg,cast,light,pose) in zip(turns,rows):
 for j,(o,opt) in enumerate(zip(t['options'],opts.split('|'))):
  obj,place,act=opt.split('/')
  o.update(object=obj,setting=place,action=act,consequence=story if not j else 'Attention moves to '+obj,assessment=why if not j else 'Secondary cue, less direct evidence for '+q)
 t.update(claim=story,false_inference='Fictional US illustration, no actual company or event implied',stakes=q,question=q,before=cast,change=story,reason=why,clue=fg,payoff=why,chosen=1)
 t['shots'][0].update(function=fn,cue=story,start=cast,change=pose,consequence=why,gaze_hands_reaction=pose,supporting_task=cast,camera_from_to='Static 16:9 study from '+fg+' to the detective',foreground=fg,subject=pose,distance=light,still_anchor=t['options'][0]['object'],light=light,sound='Silent illustration',silence='Entire frame',handoff='Independent still',muted=story,frames=1,beats=[])
for f,data in [('direction',turns),('script',script)]:Path(f+'.json').write_text(json.dumps(data,indent=2))
d.plan(Path.cwd(),script,[])
