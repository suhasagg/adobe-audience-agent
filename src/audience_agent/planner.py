from .llm import model
from .models import Plan
async def make_plan(goal):
    return await model().with_structured_output(Plan).ainvoke(
    "Build a minimal safe DAG using only inventory,size,duplicates,size_change,create,optimize,buying_group. write=true only for create. Goal:"+goal)
