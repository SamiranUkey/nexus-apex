from nexus_apex.tools.shell import ShellExecutor
from nexus_apex.tools.filesystem import FileSystem

class ToolDispatcher:
    """
    The Central Hub for all Nexus Apex tools.
    Routes tool requests from agents to the correct execution module.
    """
    def __init__(self):
        self.shell = ShellExecutor()
        self.fs = FileSystem()
        
        # Mapping of tool names to their functions
        self.registry = {
            "execute_shell": self.shell.execute,
            "read_file": self.fs.read,
            "write_file": self.fs.write,
            "patch_file": self.fs.patch,
            "list_files": self.fs.list_files
        }

    def call_tool(self, tool_name: str, **kwargs):
        if tool_name not in self.registry:
            return f"Error: Tool '{tool_name}' not found in registry."
        
        try:
            func = self.registry[tool_name]
            return func(**kwargs)
        except TypeError as e:
            return f"Tool Argument Error: {str(e)}"
        except Exception as e:
            return f"Unexpected Tool Error: {str(e)}"

if __name__ == "__main__":
    dispatcher = ToolDispatcher()
    print(f"Listing files: {dispatcher.call_tool('list_files')}")
    dispatcher.call_tool('write_file', path="dispatcher_test.txt", content="Tool Dispatcher Online")
    print(f"Read test: {dispatcher.call_tool('read_file', path='dispatcher_test.txt')}")
