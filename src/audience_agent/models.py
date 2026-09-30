from typing import Any,Literal,TypedDict
from pydantic import BaseModel,Field
class Principal(BaseModel):
    tenant_id:str; user_id:str; permissions:set[str]=set()
class Step(BaseModel):
    id:str; capability:Literal["inventory","size","duplicates","size_change","create","optimize","buying_group"]
    objective:str; depends_on:list[str]=Field(default_factory=list); write:bool=False
class Plan(BaseModel): goal:str; steps:list[Step]
class Result(BaseModel):
    step_id:str; status:Literal["ok","failed","needs_approval"]; data:dict[str,Any]=Field(default_factory=dict)
class State(TypedDict,total=False):
    run_id:str; thread_id:str; principal:dict; goal:str; plan:dict; results:dict
    memories:list[dict]; pending_step:str|None; approved:bool; final:str
