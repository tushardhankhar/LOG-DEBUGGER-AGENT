from crewai import Crew
from agents.debug_agent import create_debug_agent
from tasks.debug_task import create_debug_task

def run_crew (error):
    agent = create_debug_agent()
    task = create_debug_task(agent,error)


    crew = Crew(
        agents = [agent],
        tasks = [task],
        verbose=True
    )

    result = crew.kickoff()
    return result