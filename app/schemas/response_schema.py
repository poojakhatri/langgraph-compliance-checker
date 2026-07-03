from pydantic import BaseModel

class ConflictPolicy(BaseModel):

    policy_id:str

    reason:str


class ComplianceResponse(BaseModel):

    target_regulation:str

    conflict_detected:bool

    conflicting_policies:list[ConflictPolicy]

    recommended_action:str
