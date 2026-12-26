"""PROJECT ORIGIN foundation scaffold."""
DIVISIONS = ('ORIGIN','CONSCIOUSNESS','MORTALITY','EXODUS','GENESIS','INFINITY','FUNDAMENTAL','INTELLIGENCE','LONGEVITY','HARMONY')
ROLES = ('planner','source_reviewer','analyst','critic','safety_reviewer','human_reviewer')
def protocol(division: str, question: str) -> dict:
    if division not in DIVISIONS:
        raise ValueError('Unknown division')
    if not question.strip() or len(question) > 4000:
        raise ValueError('Question must contain 1–4000 characters')
    return {'version':'0.1.0','division':division,'question':question.strip(), 'status':'planned_not_executed','roles':list(ROLES),'hypotheses':[],'sources':[],'findings':[],'evidence_status':'uninvestigated','limits':{'network':False,'paid_calls':0,'agent_iterations':0},'human_review_required':True}
