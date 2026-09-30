from ..models import Result
from ..llm import model
class OptimizeAgent:
    async def run(self,s,c):
        r=await model().ainvoke("Use only evidence. Optimize audience for reach, overlap, freshness, consent, propensity, suppression and activation readiness; state gaps. Goal:"+s.objective+" Evidence:"+repr(c.get("evidence",[])))
        return Result(step_id=s.id,status="ok",data={"recommendation":r.content})
