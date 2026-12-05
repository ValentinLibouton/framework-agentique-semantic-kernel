from mistralai import utils
import semantic_kernel
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai import FunctionChoiceBehavior
from semantic_kernel.connectors.ai.mistral_ai.services.mistral_ai_chat_completion import (
    MistralAIChatCompletion
)
from semantic_kernel.connectors.ai.mistral_ai.prompt_execution_settings.mistral_ai_prompt_execution_settings import (
    MistralAIChatPromptExecutionSettings,
)
from semantic_kernel.contents import ChatHistory
from semantic_kernel.utils.logging import setup_logging
from semantic_kernel.connectors.mcp import MCPStdioPlugin, MCPStreamableHttpPlugin

import logging
import os
from pathlib import Path
import asyncio
from dotenv import load_dotenv
load_dotenv("variables.env")



chat_service = MistralAIChatCompletion(
    ai_model_id="mistral-small-latest",
    api_key=os.getenv("MISTRAL_API_KEY"),
)

settings = MistralAIChatPromptExecutionSettings()
settings.function_choice_behavior = FunctionChoiceBehavior.Auto()





setup_logging()
logging.getLogger("semantic_kernel.connectors.mcp").setLevel(logging.DEBUG)

kernel = Kernel()
kernel.add_service(chat_service)

history = ChatHistory()
system_message = """
You are a conversational agent. You assist users in interacting with BaseX.
You are particularly skilled at writing XQuery queries for XML documents.
You can call functions to obtain the information you need.
"""
history.add_system_message(system_message)

xml_dir_str = os.getenv("XML_DIR")
if not xml_dir_str:
    raise RuntimeError("XML_DIR environment variable not set.")
XML_DIR = Path(xml_dir_str)


async def chat() -> bool:
    """
    Continuously prompt the user for input and show the assistant's response.
    Type 'exit' to exit.
    """
    try:
        user_input = input("User:> ")
    except (KeyboardInterrupt, EOFError):
        print("\n\nExiting chat...")
        return False
    if user_input.lower().strip() == "exit":
        print("\n\nExiting chat...")
        return False

    history.add_user_message(user_input)
    result = await chat_service.get_chat_message_content(history, settings, kernel=kernel)
    if result:
        print(f"Mosscap:> {result}")
        history.add_message(result)

    return True

async def main() -> None:
    # Create a plugin from the MCP server config and add it to the kernel.
    # The MCP server plugin is defined using the MCPStdioPlugin class.
    # The command and args are specific to the MCP server you want to run.
    # For example, the BaseX MCP Server uses `...` to run the server.
    # There are also MCPSsePlugin and MCPStreamableHttpPlugin, which take a URL.
    async with MCPStreamableHttpPlugin(
        name="BaseX",
        description="Plugin for querying XML databases with BaseX",
        #command="python",
        #args=["server_basex.py"],
        url="http://127.0.0.1:8000/mcp"
    ) as basex_plugin:
        # instead of using this async context manager, you can also use:
        # await basex_plugin.connect()
        # and then await basex_plugin.close() at the end of the program.

        # Add the plugin to the kernel.
        kernel.add_plugin(basex_plugin)

        # Start the chat loop.
        print("Welcome to the chat bot!\n  Type 'exit' to exit.\n")
        chatting = True
        while chatting:
            chatting = await chat()


if __name__ == '__main__':
    asyncio.run(main())
