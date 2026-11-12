from agent_framework.orchestrations import SequentialBuilder


def build_sequential_workflow(create_test_plan_agent):
    # No with_request_info(): the agent runs straight through without pausing for approval.
    return SequentialBuilder(participants=[create_test_plan_agent])
