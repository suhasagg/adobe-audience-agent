from ..models import Result
from ..llm import model
class BuyingGroupAgent:
    async def run(self,s,c):
        r=await model().ainvoke("From supplied first-party and intent evidence, recommend B2B personas/roles, product-intent rationale, confidence, missing mappings and activation prerequisites. Never invent CRM facts. Goal:"+s.objective+" Evidence:"+repr(c.get("evidence",[])))
        return Result(step_id=s.id,status="ok",data={"buying_group":r.content})
