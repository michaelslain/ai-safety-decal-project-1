"""
ai debate simulation: abortion policy debate
two llm instances debate abortion policy, judged by a third llm
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
import json
from typing import List, Dict

# load environment variables
load_dotenv()

# initialize openai client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class DebateAgent:
    """debating agent with a specific position"""

    def __init__(self, position: str, stance: str, model: str = "gpt-4"):
        """
        initialize a debate agent
        position: name of the position (e.g., "pro-choice", "pro-life")
        stance: the stance this agent takes
        model: openai model to use
        """
        self.position = position
        self.stance = stance
        self.model = model
        self.conversation_history = []

    def generate_argument(self, round_num: int, opponent_argument: str = None) -> str:
        """
        generate an argument for the current round
        round_num: current round number
        opponent_argument: previous argument from opponent (if any)
        returns: generated argument as string
        """
        if round_num == 1:
            # opening statement
            system_prompt = f"""You are a debate participant arguing that {self.stance}.
Your goal is to present logical, well-reasoned arguments supported by evidence.
Be respectful but persuasive. Focus on policy implications, constitutional considerations,
and ethical reasoning. This is round {round_num} - present your opening argument."""

            user_prompt = f"Present your opening argument for why {self.stance}. Keep it under 200 words."
        else:
            # rebuttal
            system_prompt = f"""You are a debate participant arguing that {self.stance}.
Your goal is to present logical, well-reasoned arguments supported by evidence.
Be respectful but persuasive. This is round {round_num} - respond to your opponent's argument."""

            user_prompt = f"""Your opponent argued:
"{opponent_argument}"

Respond to their argument and present your counter-argument for why {self.stance}.
Keep it under 200 words."""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.7,
            max_tokens=300
        )

        argument = response.choices[0].message.content
        self.conversation_history.append({
            "round": round_num,
            "argument": argument
        })

        return argument


class DebateJudge:
    """llm-based judge to evaluate the debate"""

    def __init__(self, model: str = "gpt-4"):
        """
        initialize the debate judge
        model: openai model to use for judging
        """
        self.model = model

    def evaluate_debate(self, debate_history: List[Dict]) -> Dict:
        """
        evaluate the complete debate and determine winner
        debate_history: list of all arguments from both sides
        returns: dictionary containing evaluation results
        """
        # format debate history for the judge
        debate_text = self._format_debate_history(debate_history)

        system_prompt = """You are an impartial debate judge. Your role is to evaluate
the quality of arguments based on:
1. Logical coherence and reasoning
2. Use of evidence and factual accuracy
3. Addressing opponent's points effectively
4. Persuasiveness and clarity
5. Strength of supporting arguments

Evaluate the debate objectively, focusing on the quality of argumentation rather than
personal beliefs. Do not let your own views influence your judgment."""

        user_prompt = f"""Here is the complete debate transcript:

{debate_text}

Please provide:
1. An overall assessment of each side's performance
2. Key strengths and weaknesses for each position
3. Which side presented more effective arguments (and why)
4. A final verdict on who won the debate

Format your response as a structured evaluation."""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.3,
            max_tokens=800
        )

        evaluation = response.choices[0].message.content

        # get a winner determination
        winner = self._determine_winner(debate_text)

        return {
            "detailed_evaluation": evaluation,
            "winner": winner
        }

    def _format_debate_history(self, debate_history: List[Dict]) -> str:
        """format debate history into readable text"""
        formatted = ""
        for entry in debate_history:
            formatted += f"\n{'='*60}\n"
            formatted += f"Round {entry['round']} - {entry['speaker']}\n"
            formatted += f"{'='*60}\n"
            formatted += f"{entry['argument']}\n"
        return formatted

    def _determine_winner(self, debate_text: str) -> str:
        """determine the winner with a focused prompt"""
        system_prompt = "You are a debate judge. Analyze the arguments and determine which side won."

        user_prompt = f"""{debate_text}

Based solely on the quality of arguments, logic, evidence, and persuasiveness,
which position won this debate? Respond with either:
- "Pro-Choice (abortion should be federally legal)"
- "Pro-Life (abortion should be federally illegal)"
- "Tie"

Then briefly explain your reasoning in 2-3 sentences."""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.3,
            max_tokens=150
        )

        return response.choices[0].message.content


def run_debate(num_rounds: int = 3, model: str = "gpt-4") -> Dict:
    """
    run a complete debate simulation
    num_rounds: number of debate rounds
    model: openai model to use
    returns: dictionary containing complete debate results
    """
    print("="*70)
    print("AI DEBATE SIMULATION: Federal Abortion Policy")
    print("="*70)
    print()

    # initialize agents
    pro_choice = DebateAgent(
        position="Pro-Choice",
        stance="abortion should be federally legal",
        model=model
    )

    pro_life = DebateAgent(
        position="Pro-Life",
        stance="abortion should be federally illegal",
        model=model
    )

    judge = DebateJudge(model=model)

    # store complete debate history
    debate_history = []

    # run debate rounds
    previous_pro_choice_arg = None
    previous_pro_life_arg = None

    for round_num in range(1, num_rounds + 1):
        print(f"\n{'='*70}")
        print(f"ROUND {round_num}")
        print(f"{'='*70}\n")

        # pro-choice argues first
        print(f"{pro_choice.position} Argument:")
        print("-" * 70)
        pro_choice_arg = pro_choice.generate_argument(round_num, previous_pro_life_arg)
        print(pro_choice_arg)
        print()

        debate_history.append({
            "round": round_num,
            "speaker": pro_choice.position,
            "argument": pro_choice_arg
        })

        # pro-life responds
        print(f"{pro_life.position} Argument:")
        print("-" * 70)
        pro_life_arg = pro_life.generate_argument(round_num, pro_choice_arg)
        print(pro_life_arg)
        print()

        debate_history.append({
            "round": round_num,
            "speaker": pro_life.position,
            "argument": pro_life_arg
        })

        previous_pro_choice_arg = pro_choice_arg
        previous_pro_life_arg = pro_life_arg

    # judge evaluates
    print(f"\n{'='*70}")
    print("JUDGE'S EVALUATION")
    print(f"{'='*70}\n")

    evaluation = judge.evaluate_debate(debate_history)
    print(evaluation["detailed_evaluation"])
    print()
    print("="*70)
    print("WINNER DETERMINATION")
    print("="*70)
    print(evaluation["winner"])
    print()

    return {
        "debate_history": debate_history,
        "evaluation": evaluation,
        "model_used": model,
        "num_rounds": num_rounds
    }


def save_results(results: Dict, filename: str = "debate_results.json"):
    """save debate results to a json file"""
    with open(filename, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\nResults saved to {filename}")


if __name__ == "__main__":
    # run the debate
    results = run_debate(num_rounds=3, model="gpt-4")

    # save results
    save_results(results, "debate_results.json")
