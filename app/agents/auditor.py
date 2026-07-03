from app.llm.ollama_model import llm
from app.data.regulations import REGULATION

import json


def auditor(state):


    policies = state["policies"]


    text = "\n".join(

        [

            d.page_content

            for d in policies

        ]

    )


    prompt=f"""

You are a compliance auditor.

Regulation:

{REGULATION['text']}

Policies:

{text}

Determine conflicts.

Return JSON only.

{{
"target_regulation":"REG_2026_PR_COMPLIANCE",

"conflict_detected":true,

"conflicting_policies":[

{{
"policy_id":"policy_001",

"reason":"..."
}}

],

"recommended_action":"..."

}}

"""


    response = llm.invoke(prompt)

    state["result"]=response

    return state
