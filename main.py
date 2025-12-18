from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
import os

os.environ["OPENAI_API_KEY"] = "sk-proj-ЗАМЕНИ_НА_СВОЙ_КЛЮЧ"
llm = ChatOpenAI(model="gpt-4o-mini")

researcher = Agent(role="Исследователь", goal="Анализ Whoosh", llm=llm, verbose=True)
writer = Agent(role="Копирайтер", goal="Контент", llm=llm)

task1 = Task(description="Найди 3 боли Whoosh клиентов", agent=researcher)
task2 = Task(description="Напиши email-кампанию", agent=writer)

crew = Crew(agents=[researcher, writer], tasks=[task1, task2])
print(crew.kickoff())
