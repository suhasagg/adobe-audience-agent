from ..models import Result
class SizeAgent:
    async def run(self,s,c):
        a=await c["repo"].inventory()
        m=[x for x in a if s.objective.lower() in str(x.get("name","")).lower()]
        return Result(step_id=s.id,status="ok",data={"matches":[{"id":x.get("id"),"name":x.get("name"),"size":x.get("size") or x.get("estimatedSize")} for x in m]})
