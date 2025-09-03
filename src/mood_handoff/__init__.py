from dotenv import load_dotenv
from agents import Agent, Runner
load_dotenv()

sad_mood = Agent(
    name="sad_mood",
    instructions="You are a caring assistant. If user is sad or stressed, suggest a positive activity (like going for a walk, listening to music, or talking to a friend)."
)

check_mood = Agent(
    name="mood_checker",
    instructions="You are an assistant. Recognize the user's mood as 'happy', 'sad', or 'stressed'. If mood is sad or stressed, HANDOFF to the appropriate agent.",
    handoffs=[sad_mood]
)

prompt = input("How is your mood today? ")

def main():
    result = Runner.run_sync(check_mood, prompt)
    print("\n Final Output:", result.final_output)

if __name__ == "__main__":
    main()
