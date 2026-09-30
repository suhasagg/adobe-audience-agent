from collections import defaultdict
from ..models import Result
class DuplicateAgent:
    async def run(self,s,c):
        groups=defaultdict(list)
        for a in await c["repo"].inventory():
            sig=" ".join(str(a.get("expression") or a.get("definition") or "").lower().split())
            if sig: groups[sig].append({"id":a.get("id"),"name":a.get("name")})
        return Result(step_id=s.id,status="ok",data={"duplicate_groups":[v for v in groups.values() if len(v)>1]})
