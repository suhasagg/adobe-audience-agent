from ..models import Result
class InventoryAgent:
    async def run(self,s,c):
        a=await c["repo"].inventory()
        return Result(step_id=s.id,status="ok",data={"audiences":a[:200],"count":len(a)})
