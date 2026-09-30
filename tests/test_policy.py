import pytest
from audience_agent.models import Principal,Step
from audience_agent.security.policy import authorize,Denied
def test_write_needs_approval():
    p=Principal(tenant_id="t",user_id="u",permissions={"manage_segments"})
    assert authorize(p,Step(id="1",capability="create",objective="x",write=True))["approval_required"]
def test_denied():
    with pytest.raises(Denied): authorize(Principal(tenant_id="t",user_id="u"),Step(id="1",capability="inventory",objective="x"))
