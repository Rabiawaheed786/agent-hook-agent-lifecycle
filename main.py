from dotenv import load_dotenv
from agents import Agent, RunContextWrapper, RunHooks, Runner, AgentHooks, function_tool, enable_verbose_stdout_logging
from typing import Any
import rich

# -----------------------------------------
load_dotenv()
enable_verbose_stdout_logging()
# -----------------------------------------

class MyRunnerHook(RunHooks):
    async def on_agent_start(self, context: RunContextWrapper, agent: Agent) -> None:
        print("💗 my agent is starts here....")

    async def on_agent_end(self, context: RunContextWrapper, agent: Agent, output: Any) -> None:
        print("💗 my agent ends here...")

    async def on_handoff(self, context: RunContextWrapper, from_agent: Agent, to_agent: Agent) -> None:
        print("💖 my on_handoff starts here.")

    async def on_tool_start(self, context: RunContextWrapper, agent: Agent, tool) -> None:
        print("💖 my_tool_start starts here...")

    async def on_tool_end(self, context: RunContextWrapper, agent: Agent, tool, result: str) -> None:
        print("💖 my on_tool_end  ends here....")

my_runner_hook = MyRunnerHook()

# ---------------------------------------------------
class MyAgentHook(AgentHooks):
    async def on_agent_start(self, context: RunContextWrapper, agent: Agent) -> None:
        print("🍎 my agent is starts here....")

    async def on_agent_end(self, context: RunContextWrapper, agent: Agent, output: Any) -> None:
        print("🍎 my agent ends here...")

    async def on_handoff(self, context: RunContextWrapper, from_agent: Agent, to_agent: Agent) -> None:
        print("🍎 my on_handoff starts here.")

    async def on_tool_start(self, context: RunContextWrapper, agent: Agent, tool) -> None:
        print("🍎 my_tool_start starts here...")

    async def on_tool_end(self, context: RunContextWrapper, agent: Agent, tool, result: str) -> None:
        print("🍎 my on_tool_end  ends here....")

# -------------------------------------------
class MySecAgentHook(AgentHooks):
    async def on_agent_start(self, context: RunContextWrapper, agent: Agent) -> None:
        print("🍏 my agent is starts here....")

    async def on_agent_end(self, context: RunContextWrapper, agent: Agent, output: Any) -> None:
        print("🍏 my agent ends here...")

    async def on_handoff(self, context: RunContextWrapper, from_agent: Agent, to_agent: Agent) -> None:
        print("🍏 my on_handoff starts here....")

    async def on_tool_start(self, context: RunContextWrapper, agent: Agent, tool) -> None:
        print("🍏 my_tool_start starts here...")

    async def on_tool_end(self, context: RunContextWrapper, agent: Agent, tool, result: str) -> None:
        print("🍏 my on_tool_end  ends here....")

#---------------------------------------------------------------------
@function_tool
def weather_tool():
    return "current weather is 55C"

# ---------------------------------------------
sec_agent = Agent(
    name="sec_agent",
    instructions="you are a helpful assistant",
    model="gpt-4.1-mini",
    hooks=MySecAgentHook()
)

# ----------------------------------------
agent = Agent(
    name="triage_agent",
    instructions="you are a helpful assistant",
    model="gpt-4.1-mini",
    hooks=MyAgentHook(),
    handoffs=[sec_agent],
    tools=[weather_tool],
)

# -----------------------------------------
result = Runner.run_sync(agent, input="call sec_agent, call weather_tool", hooks=my_runner_hook)
rich.print(result.final_output)
