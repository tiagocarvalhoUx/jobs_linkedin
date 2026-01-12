from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from jobs_linkedin.tools.linkedin import LinkedInTool
import os
from dotenv import load_dotenv
from pathlib import Path
import os
from crewai import LLM

# Caminho absoluto para o arquivo .env
env_path = Path(__file__).resolve().parent.parent.parent / '.env'

print(f"Procurando .env em: {env_path}")
print(f"Arquivo .env existe? {env_path.exists()}")

# Carregar variáveis de ambiente
load_dotenv(dotenv_path=env_path)

# Verificar OPENAI_API_KEY
print(f"OPENAI_API_KEY: {os.getenv('OPENAI_API_KEY')[:20]}..." if os.getenv('OPENAI_API_KEY') else "None")

# Configurar o LLM da OpenAI
openai_llm = LLM(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

@CrewBase
class JobsLinkedinCrew():
	"""JobsLinkedin crew"""
	agents_config = 'config/agents.yaml'
	tasks_config = 'config/tasks.yaml'

	@agent
	def researcher(self) -> Agent:
		return Agent(
			config=self.agents_config['researcher'],
			tools=[SerperDevTool(), ScrapeWebsiteTool(), LinkedInTool()],
			allow_delegation=False,
			verbose=True,
			llm=openai_llm
		)

	@agent
	def matcher(self) -> Agent:
		return Agent(
			config=self.agents_config['matcher'],
			tools=[SerperDevTool(), ScrapeWebsiteTool()],
			allow_delegation=False,
			verbose=True,
			llm=openai_llm
		)

	@agent
	def communicator(self) -> Agent:
		return Agent(
			config=self.agents_config['communicator'],
			tools=[SerperDevTool(), ScrapeWebsiteTool()],
			allow_delegation=False,
			verbose=True,
			llm=openai_llm
		)
	
	@agent
	def reporter(self) -> Agent:
		return Agent(
			config=self.agents_config['reporter'],
			allow_delegation=False,
			verbose=True,
			llm=openai_llm
		)
	
	@task
	def research_jobs_task(self) -> Task:
		return Task(
			config=self.tasks_config['research_jobs_task'],
			agent=self.researcher(),
		)

	@task
	def match_and_score_jobs_task(self) -> Task:
		return Task(
			config=self.tasks_config['match_and_score_jobs_task'],
			agent=self.matcher(),
			context=[self.research_jobs_task()],
		)
	
	@task
	def outreach_strategy_task(self) -> Task:
		return Task(
			config=self.tasks_config['outreach_strategy_task'],
			agent=self.communicator(),
			context=[self.match_and_score_jobs_task()],
		)
	
	@task
	def report_candidates_task(self) -> Task:
		return Task(
			config=self.tasks_config['report_jobs_task'],
			agent=self.reporter(),
			context=[self.research_jobs_task(), self.match_and_score_jobs_task(), self.outreach_strategy_task()],
			file_output='report.md'
		)

	@crew
	def crew(self) -> Crew:
		"""Creates the JobsLinkedin crew"""
		return Crew(
			agents=self.agents,
			tasks=self.tasks,
			process=Process.sequential,
			verbose=True,
		)

		