from agents import Agent, Runner, function_tool
import asyncio
from connection import config


@function_tool
def roll_dice(sides: int = 6) -> int:
    import random
    return random.randint(1, sides)

@function_tool
def generate_event() -> str:
    import random
    events = [
        "You found a mysterious cave.",
        "A wild monster appears!",
        "You triggered a trap!",
        "A sudden storm approaches."
    ]
    return random.choice(events)


narrator_agent = Agent(
    name="NarratorAgent",
    instructions=(
        "You narrate the adventure story and describe events based on player choices. "
        "Use the generate_event tool to add dynamic events."
    ),
    tools=[generate_event],
)

monster_agent = Agent(
    name="MonsterAgent",
    instructions=(
        "You manage combat scenes. Use the roll_dice tool to decide the outcome of fights."
    ),
    tools=[roll_dice],
)

item_agent = Agent(
    name="ItemAgent",
    instructions=(
        "You handle inventory and rewards. Use the roll_dice tool to determine the rarity of items found."
    ),
    tools=[roll_dice],
)


main_agent = Agent(
    name="GameMasterAgent",
    instructions=(
        "You run a fantasy text adventure game. Based on player's input, "
        "handoff to the NarratorAgent for story progression, MonsterAgent for combat, "
        "and ItemAgent for inventory and rewards."
    ),
    handoffs=[narrator_agent, monster_agent, item_agent],
)


async def main():
    print("🎮 Welcome to the Fantasy Adventure Game!\n")
    user_input = input("💬 What would you like to do? (e.g., explore, fight, loot, continue):\n> ")

    result = await Runner.run(
        main_agent,
        input=user_input,
        run_config=config
    )

    print("\n--- Game Response ---")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())