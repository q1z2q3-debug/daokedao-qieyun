import json,os
p=os.path.join(os.path.dirname(__file__),'data.json')
d=json.load(open(p,encoding='utf-8'))
d.update({
 "1":{"h0":"切","ring":["劉","顏","盧","李","蕭","辛","薛","魏"],"vol":"卷一　導讀","sub":"開皇論韻　八人同詣","verdict":"切韻者，非切字之謂，乃切南北古今之音而歸於一之謂也。","head":"切","fan":""},
 "2":{"h0":"卷","ring":["平","上","去","入"],"vol":"卷一　導讀","sub":"五卷　百九十四韻","verdict":"百九十四韻者，非數之謂，乃南北古今之音未盡分、而法已立之謂也。","head":"卷","fan":""},
 "3":{"h0":"音","ring":["反","切","小","韻","同","音","聚","組"],"vol":"卷一　導讀","sub":"三千六百五十五小韻　一萬七千二百三十二字","verdict":"小韻者，非字之聚，乃音之聚之謂也；反切者，非注之具，乃音之階之謂也。","head":"音","fan":""},
})
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('data',len(d))
