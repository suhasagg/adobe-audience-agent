from ..models import Principal,Step
class Denied(PermissionError): pass
def authorize(p:Principal,s:Step):
    required="manage_segments" if s.write else "view_segments"
    if required not in p.permissions: raise Denied(f"requires {required}")
    return {"allowed":True,"approval_required":s.write}
