from langchain_core.tools import tool
from tavily import TavilyClien

from config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)

@tool   # This tells treat the following function as a tool that an AI agent can use
def web_search(query: str) -> str:
    """
    Search the web for software pricing,
    product features,
    comparisons and plans.
    """

    result = client.search(
        query=query,
        max_results=2
    )

    summaries = []

    for r in result["results"]:
        summaries.append(f"{r['title']}\n{r['content']}")
    return "\n\n".join(summaries)   # combines all list elements into one string and each result is separated by two blank lines


@tool
def pricing_calculator(
    base_price: float,      # Price for one user
    seats: int,         #Number of users
    frequency: str,     #Billing Frequency - monthly or annually
) -> str:
    """
    Calculate subscription price.
    Parameters:
        -base_price:
            Price per seat.
            
        -seats:
            Number of users.

        -frequency:
            monthly or annual
    """

    if frequency not in [
        "monthly",
        "annual",
    ]:
        return "Frequency must be monthly or annual."

    total = base_price * seats

    if frequency == "annual":
        total *= 12
        total *= 0.85

    return (
        f"Total cost for {seats} users "
        f"is ${total:.2f}"
    ) cost for {seats} users "
        f"is ${total:.2f}"
    )cost for {seats} users "
        f"is ${total:.2f}"
    )