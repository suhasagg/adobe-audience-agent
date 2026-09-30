from ..models import Result
class SizeChangeAgent:
    async def run(self,s,c):
        out=[]
        for h in c.get("history",[]):
            old,new=h.get("previous_size"),h.get("current_size")
            if isinstance(old,(int,float)) and old and isinstance(new,(int,float)):
                pct=(new-old)/old*100
                if abs(pct)>=h.get("threshold_pct",20): out.append({**h,"change_pct":round(pct,2)})
        return Result(step_id=s.id,status="ok",data={"significant_changes":out})
