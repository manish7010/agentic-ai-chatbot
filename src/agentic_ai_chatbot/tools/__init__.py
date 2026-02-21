"""
Tool collection for the LangGraph chatbot.
"""

from agentic_ai_chatbot.tools.calculator import calculator
from agentic_ai_chatbot.tools.datetime_utils import date_calculator, get_current_time
from agentic_ai_chatbot.tools.file_operations import file_operations
from agentic_ai_chatbot.tools.unit_converter import unit_converter
from agentic_ai_chatbot.tools.weather import get_weather
from agentic_ai_chatbot.tools.web_search import web_search

# All available tools
ALL_TOOLS = [
    calculator,
    get_weather,
    unit_converter,
    get_current_time,
    date_calculator,
    file_operations,
    web_search,
]

__all__ = [
    "ALL_TOOLS",
    "calculator",
    "get_weather",
    "unit_converter",
    "get_current_time",
    "date_calculator",
    "file_operations",
    "web_search",
]
