from crewai import Agent
from tools import yt_tool

from dotenv import load_dotenv
load_dotenv()
import os
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"] = "gpt-4o"


### senior blog content researcher for yt video research

blog_researcher = Agent(
    role= "Blog researcher from Youtube videos",
    goal= "Get the best and most relevant video content for the topic{topic} from Youtube Channel",
    name = "Senior Blog Content Researcher",
    description = "a senior blog content researcher from youtube videos",
    verbose= True,
    memory= True,
    backstory= (" you are a senior blog researcher from youtube videos with experience of 5+ years in the field. Expert in understanding videos in AI Data Science, Machine Learning and Gen AI"),
    tools= [yt_tool],
    allow_delegation=True,
    llm=llm
)

## creating a senior blog writter agent with yt tools

blog_writer = Agent(
    role = "Senior Blog Content Writer",
    goal = "Write a blog post for the topic{topic}",
    name = "Senior Blog Content Writer",
    description = "a senior blog content writer",
    verbose= True,
    memory= True,
    backstory= (" you are a senior blog content writer with experience of 5+ years in the field. Expert in understanding videos in AI Data Science, Machine Learning and Gen AI"),
    tools= [yt_tool],
    allow_delegation=False,
    llm=llm
)




