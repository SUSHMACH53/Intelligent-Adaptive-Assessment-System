import math

def metrics(results):
    errors=[r['error'] for r in results]
    rmse=math.sqrt(sum(e**2 for e in errors)/len(errors))
    mae=sum(errors)/len(errors)
    return rmse,mae

def compare(results):
    static=sum(r['true'] for r in results)/len(results)
    adaptive=sum(r['pred'] for r in results)/len(results)
    return {"static_avg":static,"adaptive_avg":adaptive}
