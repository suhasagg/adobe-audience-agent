from audience_agent.memory.manager import memory
def test_tenant_isolation():
    memory.semantic("t1","u","premium customer definition")
    assert memory.recall("t2","u","premium")==[]
