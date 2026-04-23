from crewai import Task

def create_debug_task(agent,error):
    return Task(
        description=f"Analyze this error and suggest a fix:\n{error}",
        expected_output="Clear explanation of issue and fix",
        agent=agent
    )