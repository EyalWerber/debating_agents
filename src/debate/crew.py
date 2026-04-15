from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent


@CrewBase
class Debate():
    """Debate crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def debater(self) -> Agent:
        return Agent(config=self.agents_config['debater'], verbose=True)

    @agent
    def judge(self) -> Agent:
        return Agent(config=self.agents_config['judge'], verbose=True)

    @task
    def propose(self) -> Task:
        return Task(config=self.tasks_config['propose'])

    @task
    def oppose(self) -> Task:
        return Task(config=self.tasks_config['oppose'])
    
    @task
    def monitor(self) -> Task:
        return Task(config=self.tasks_config['monitor'])
    
    @task
    def decide(self) -> Task:
        return Task(config=self.tasks_config['decide'])
    

    def debate_round_crew(self) -> Crew:
        debater1 = Agent(config=self.agents_config['debater'], name="Debater 1", verbose=True)
        debater2 = Agent(config=self.agents_config['debater'], name="Debater 2", verbose=True)
        propose_task = Task(config=self.tasks_config['propose'], agent=debater1)
        oppose_task  = Task(config=self.tasks_config['oppose'],  agent=debater2, context=[propose_task])
        monitor_task = Task(
            config=self.tasks_config['monitor'],
            agent=self.judge(),
            context=[propose_task, oppose_task],
        )
        return Crew(
            agents=[debater1, debater2, self.judge()],
            tasks=[propose_task, oppose_task, monitor_task],
            process=Process.sequential,
            verbose=True,
        )

    def decide_crew(self) -> Crew:
        decide_task = Task(config=self.tasks_config['decide'], agent=self.judge())
        return Crew(
            agents=[self.judge()],
            tasks=[decide_task],
            process=Process.sequential,
            verbose=True,
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Debate crew"""

        return Crew(
            agents=self.agents, 
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
