from mcp.server.fastmcp import FastMCP
import logging

logging.basicConfig(level=logging.INFO)
# File Tools
from tools.file_tools import (
    list_files,
    read_file,
    write_file,
    append_file,
    create_directory,
    delete_file,
    rename_file,
)

# System Tools
from tools.system_tools import (
    current_directory,
    current_time,
    system_info,
    disk_usage,
)

# Math Tools
from tools.math_tools import (
    add,
    subtract,
    multiply,
    divide,
    percentage,
    factorial,
    average,
)

# Text Tools
from tools.text_tools import (
    word_count,
    line_count,
    find_text,
    replace_text,
)

mcp = FastMCP("Developer Toolbox MCP")


# -------------------------
# Register File Tools
# -------------------------

mcp.tool()(list_files)
mcp.tool()(read_file)
mcp.tool()(write_file)
mcp.tool()(append_file)
mcp.tool()(create_directory)
mcp.tool()(delete_file)
mcp.tool()(rename_file)


# -------------------------
# Register System Tools
# -------------------------

mcp.tool()(current_directory)
mcp.tool()(current_time)
mcp.tool()(system_info)
mcp.tool()(disk_usage)


# -------------------------
# Register Math Tools
# -------------------------

mcp.tool()(add)
mcp.tool()(subtract)
mcp.tool()(multiply)
mcp.tool()(divide)
mcp.tool()(percentage)
mcp.tool()(factorial)
mcp.tool()(average)


# -------------------------
# Register Text Tools
# -------------------------

mcp.tool()(word_count)
mcp.tool()(line_count)
mcp.tool()(find_text)
mcp.tool()(replace_text)


if __name__ == "__main__":
    mcp.run()