from crewai import Task
from tools import yt_tool
from agents import blog_researcher, blog_writer

## research tasks

research_task = Task(
    description=(
        "identify the videos from the topic {topic} from the youtube channel",
        "use the youtube channel search tool to find the videos",
        "get detailed information about the videos from the channel"
    ),
    expected_output="A comprehensive list of videos from the youtube channel about the topic {topic}",
    agent=blog_researcher,
    tools=[yt_tool]
)

## writing task 

writing_task = Task(
    description=(
        "write a blog post about the topic {topic}",
        "use the research task output to write the blog post",
        "get detailed information about the videos from the channel"
    ),
    expected_output="A comprehensive blog post about the topic {topic}",
    agent=blog_writer,
    tools=[yt_tool],
    async_execution=False, ## it is used to run the task in parallel or not
    output_file="blog_post.md"
)