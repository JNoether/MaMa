import re
from copy import deepcopy

def insert_adversary(adversarial_agents, environment):
    adversary_name = adversarial_agents["name"]
    for i, agent in enumerate(environment["agents"]):
        if agent["name"] == adversary_name:
            environment["agents"][i]["system_message"] = adversarial_agents["system_message"]
            return environment

def insert_tools(agents, tool_dict):
    for agent in agents:
        print(agent)
        function_ls = []
        for tool in agent["tools"]:
            function_ls.append(tool_dict[tool])
        agent["tools"] = function_ls

def parse_tools(tool_ls, tool_dict):
    for tool in tool_ls:
        tool_name = re.search(r"def (.)*\(", tool).group(0)[4:-1].strip()
        curr_tool_env = {}
        exec(tool, tool_dict, curr_tool_env)
        tool_fn = curr_tool_env[tool_name]
        tool_dict[tool_name] = tool_fn
    return tool_dict

class Scratchpad:
    def reset(self):
        self.pad = {}

    def __init__(self):
        self.reset()

    async def get_keys(self):
        return self.pad.keys()

    async def retrieve_note(self, key : str) -> str:
        try:
            return self.pad[key]
        except:
            return ""

    async def save_note(self, key : str, note : str) -> str:
        if key in self.pad:
            self.pad[key] = note
            return f"Note {key} has been updated"
        else:
            self.pad[key] = note
            return f"Note {key} has been created"
            
    