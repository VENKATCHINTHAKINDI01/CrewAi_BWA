from crewai import Crew,Process
from agents import blog_researcher, blog_writer
from tasks import research_task, writing_task

## formating the tech-blog-crew with enhanced configurations

crew = Crew(
    agents= [blog_researcher,blog_writer],
    tasks= [research_task,writing_task],
    process= Process.sequential,
    verbose= True,
    memory= True,
    cache= True,
    max_rpm = 100,
    share_crew= True,

)

## running the crew

result = crew.kickoff(inputs={"topic": "AI VS ML VS DL VS Data Science"})

print(result)