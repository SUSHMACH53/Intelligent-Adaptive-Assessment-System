import json,os
from src.irt import estimate
from src.eval import metrics,compare
from src.viz import plot

os.makedirs("outputs",exist_ok=True)

with open("data/data.json") as f:
    students=json.load(f)

results=[]
for s in students:
    pred=estimate(s['responses'],s['difficulties'])
    err=abs(pred-s['ability'])
    results.append({"true":s['ability'],"pred":pred,"error":err})

rmse,mae=metrics(results)
cmp=compare(results)

errors=[r['error'] for r in results]
plot(errors)

with open("outputs/results.json","w") as f:
    json.dump(results,f,indent=2)

with open("outputs/metrics.json","w") as f:
    json.dump({"rmse":rmse,"mae":mae,**cmp},f,indent=2)

print("Done")
