from .client import AEPClient
class AudienceRepository:
    def __init__(self,client=None): self.client=client or AEPClient()
    async def inventory(self):
        x=await self.client.list_segments()
        if isinstance(x,list): return x
        return x.get("segments",x.get("children",[]))
    async def create(self,payload): return await self.client.create_segment(payload)
