import httpx
from tenacity import retry,stop_after_attempt,wait_exponential
from ..config import settings
class AEPClient:
    def headers(self):
        return {"Authorization":f"Bearer {settings.aep_access_token}","x-api-key":settings.aep_api_key,
        "x-gw-ims-org-id":settings.aep_org_id,"x-sandbox-name":settings.aep_sandbox,"Content-Type":"application/json"}
    @retry(stop=stop_after_attempt(3),wait=wait_exponential(min=1,max=8))
    async def request(self,method,path,**kw):
        async with httpx.AsyncClient(base_url=settings.aep_base_url,timeout=30) as c:
            r=await c.request(method,path,headers=self.headers(),**kw); r.raise_for_status()
            return r.json() if r.content else {}
    async def list_segments(self): return await self.request("GET","/data/core/ups/segment/definitions")
    async def create_segment(self,payload): return await self.request("POST","/data/core/ups/segment/definitions",json=payload)
