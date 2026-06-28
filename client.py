import asyncio

from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


server = StdioServerParameters(
    command="python",
    args=["server.py"],
)


TOOLS = {
    "1": ("list_files", ["path"]),
    "2": ("read_file", ["path"]),
    "3": ("write_file", ["path", "content"]),
    "4": ("append_file", ["path", "content"]),
    "5": ("create_directory", ["path"]),
    "6": ("delete_file", ["path"]),
    "7": ("rename_file", ["old_path", "new_path"]),
    "8": ("current_directory", []),
    "9": ("current_time", []),
    "10": ("system_info", []),
    "11": ("disk_usage", ["path"]),
}


async def main():

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            while True:

                print("\n============================")
                print(" Developer Toolbox MCP")
                print("============================")

                print("1. List Files")
                print("2. Read File")
                print("3. Write File")
                print("4. Append File")
                print("5. Create Directory")
                print("6. Delete File")
                print("7. Rename File")
                print("8. Current Directory")
                print("9. Current Time")
                print("10. System Info")
                print("11. Disk Usage")
                print("0. Exit")

                choice = input("\nChoose: ")

                if choice == "0":
                    break

                if choice not in TOOLS:
                    print("Invalid choice")
                    continue

                tool_name, params = TOOLS[choice]

                arguments = {}

                for param in params:
                    value = input(f"{param}: ")

                    if value == "" and param == "path":
                        value = "."

                    arguments[param] = value

                result = await session.call_tool(tool_name, arguments)

                print("\nResult:\n")

                if result.structuredContent:
                    print(result.structuredContent)
                else:
                    for item in result.content:
                        print(item.text)


if __name__ == "__main__":
    asyncio.run(main())