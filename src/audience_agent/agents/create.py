from pydantic import BaseModel
from ..models import Result
from ..llm import model
class Proposal(BaseModel): name:str; description:str; expression:str
class CreateAgent:
    async def run(self,s,c):
        p=await model().with_structured_output(Proposal).ainvoke(
        "Create a conservative audience segment proposal. Never invent XDM paths; use ${UNRESOLVED_FIELD} if unknown. Goal:"+s.objective)
        d=p.model_dump(); unresolved="UNRESOLVED_FIELD" in d["expression"]
        if not c.get("approved"): return Result(step_id=s.id,status="needs_approval",data={"proposal":d,"unresolved_schema":unresolved})
        if unresolved: return Result(step_id=s.id,status="failed",data={"reason":"resolve XDM schema first","proposal":d})
        return Result(step_id=s.id,status="ok",data={"created":await c["repo"].create(d)})
