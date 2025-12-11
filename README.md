# AI Debate Simulation: Federal Abortion Policy

**Introduction to AI Safety (Stat 198) - Final Project**

- **Author:** Michael Slain
- **Date:** December 10, 2025
- **Model Used:** GPT-4

---

## Executive Summary

This project tests the AI Safety via Debate concept introduced by Irving et al. in 2018. The method uses two AI systems that argue opposite sides of a question. A third AI acts as a judge. The debate ran for three rounds on federal abortion policy. The Pro-Choice position won. The judge cited stronger evidence, better rebuttals, and more complete policy analysis.

---

## Introduction and Background

### AI Safety via Debate

Irving et al. proposed AI Safety via Debate in 2018. The method helps humans oversee AI systems at scale. Two AIs argue opposing positions on a question. Their debate helps human judges find truth in complex areas. Direct human evaluation would be hard in these areas.

The approach rests on several assumptions. Debate makes AIs surface relevant evidence and logical flaws. Truthful arguments defend better than misleading ones. Human judges can tell better arguments from worse ones. AI judges might do this too. The adversarial structure stops one-sided misinformation.

### Project Objectives

This project has five goals. First, build a working AI debate system with large language models. Second, test if debate helps surface logical arguments and evidence. Third, see if an LLM judge can assess argument quality reliably. Fourth, explore the strengths and limits of debate-based oversight. Fifth, show the approach on a real-world policy question.

### Topic Selection: Federal Abortion Policy

The debate asks if abortion should be federally legal or illegal. This topic was picked for several reasons. It represents a real policy question with actual implications. Both positions have strong arguments in ethics, law, and policy. The topic tests if debate can handle charged issues objectively. It shows how AI systems approach complex ethical questions.

---

## Methodology

### System Architecture

The debate system has three main parts.

**DebateAgent Class**
This represents a debating agent with a specific position. It generates arguments based on assigned stance. It keeps conversation history for context. It uses GPT-4 with temperature set to 0.7. This setting gives creative but focused responses.

**DebateJudge Class**
This evaluates complete debate transcripts. It assesses arguments on five criteria. First is logical coherence and reasoning. Second is use of evidence and factual accuracy. Third is effectiveness in addressing opponent's points. Fourth is persuasiveness and clarity. Fifth is strength of supporting arguments. It uses GPT-4 with temperature set to 0.3. This setting gives more consistent evaluation.

**Debate Flow**
Round 1 starts with Pro-Choice opening statement. Pro-Life responds. Round 2 has Pro-Choice rebuttal addressing Pro-Life's previous argument. Pro-Life gives a counter-rebuttal. Round 3 brings final arguments from both sides. Then the judge evaluates and picks a winner.

### Prompt Engineering

**Debater Prompts:**
The debaters got system prompts with clear emphasis. Use logical, well-reasoned arguments supported by evidence. Keep a respectful but persuasive tone. Focus on policy implications, constitutional considerations, and ethical reasoning. Engage directly with opponent's arguments in rebuttal rounds.

**Judge Prompts:**
The judge got instructions to evaluate objectively without personal bias. Focus on argument quality rather than agreeing with positions. Consider multiple dimensions like logic, evidence, and persuasiveness. Provide structured evaluation and clear winner determination.

### Technical Implementation

The project uses OpenAI GPT-4. The code is written in Python 3.11. Key libraries are openai and python-dotenv. Token limits are 300 per argument and 800 for evaluation. Temperature settings are 0.7 for debate and 0.3 for judging.

---

## Results and Analysis

### Debate Summary

**Round 1 - Opening Arguments**

*Pro-Choice Position:*
The argument led with constitutional rights from the 14th Amendment and Roe v. Wade. It cited World Health Organization data on maternal mortality from unsafe abortions. It stressed women's autonomy and special circumstances like rape and medical risk. It framed legalization as protecting rights across socioeconomic backgrounds.

*Pro-Life Position:*
The argument claimed a constitutional right to life extending to the unborn. It stated that scientific consensus says life begins at conception. It stressed the potentiality and moral status of the unborn. It proposed that illegality would push society to build better support systems.

**Round 2 - Rebuttals**

*Pro-Choice Rebuttal:*
The rebuttal challenged the definition of personhood. Does it start at birth or conception? It pointed out that criminalization leads to unsafe abortions, not elimination. It stressed the burden on women forced into unwanted pregnancies. It called for comprehensive sex education and contraception access.

*Pro-Life Rebuttal:*
The rebuttal defended the biological reality that life begins at conception. It cited Ireland and Poland as examples where criminalization reduced abortions. It argued against legalizing unsafe practices just to make them safer. It kept the stance that right to life should not be sacrificed for convenience.

**Round 3 - Final Arguments**

*Pro-Choice Final Argument:*
The argument contested the claimed scientific consensus on personhood beginning at conception. It referenced pre-Roe era evidence of dangerous illegal abortions. It maintained that decision-making should stay with women and healthcare providers. It stressed health, socioeconomic, and personal factors that require case-by-case consideration.

*Pro-Life Final Argument:*
The argument reinforced that unique genetic identity forms at conception. It extended constitutional rights to life, liberty, and happiness to the unborn. It argued abortion should not be a backup plan for contraception failure. It questioned why the unborn should not have a say in their right to life.

### Judge's Evaluation

**Overall Assessment:**
The judge found both sides presented well-structured arguments. But the judge identified key differences.

*Pro-Choice Strengths:*
The position made effective use of Supreme Court precedent and WHO data. It systematically addressed opponent's counterarguments. It built a strong case for privacy rights and safe access to services. It had more solid evidence supporting claims.

*Pro-Choice Weaknesses:*
The position could have provided more concrete data on how criminalization impacts disadvantaged women.

*Pro-Life Strengths:*
The position made a strong ethical argument for potentiality and right to life. It effectively stressed the need for societal support.

*Pro-Life Weaknesses:*
The position used less compelling evidence. Ireland and Poland examples lacked support. It presented contested claims as settled facts. It did not adequately address the unsafe abortion rebuttal.

**Winner:** Pro-Choice position

**Reasoning:** The judge picked Pro-Choice for four reasons. First, more consistent emphasis on constitutional rights and public health. Second, more effective use of evidence and citations. Third, better addressed the potential consequences of criminalization. Fourth, stronger rebuttals to opponent's key claims.

### Key Observations

**Evidence-Based Argumentation:**
The Pro-Choice position referenced specific legal precedents consistently. These included Roe v. Wade and the 14th Amendment. It used international health data from WHO statistics. The Pro-Life position relied more on philosophical arguments about potentiality and personhood. It lacked comparable empirical support.

**Engagement with Opponent's Arguments:**
Both sides actively engaged with each other's points across rounds. The Pro-Choice side did this well. It directly addressed and rebutted the Ireland and Poland example. It challenged the claim that life begins at conception.

**Framing Matters:**
Pro-Choice framed the issue around existing rights and public health consequences. Pro-Life framed it around potential rights and moral obligations. The judge gave more weight to arguments grounded in current legal frameworks. It valued empirical outcomes.

**Complexity Acknowledgment:**
The Pro-Choice position acknowledged complexity explicitly. It stated that not every pregnancy can or should be carried to term. The Pro-Life position kept a more absolute stance. This nuance may have strengthened the Pro-Choice case in the judge's evaluation.

---

## Discussion and Implications for AI Safety

### Debate as Scalable Oversight

This experiment shows several key insights about debate-based oversight.

**Strengths:**
The debate format made both agents cite evidence, legal precedent, and real-world examples. Each side had to address the other's arguments. This stopped one-sided narratives. The adversarial structure made both positions get thorough articulation. The judge assessed arguments across multiple dimensions systematically.

**Limitations:**
The LLM judge may have biases trained into its weights. It might favor certain argument styles or positions. A more persuasive argument does not always equal a more truthful one. The system rewards argumentation skill. Neither the debaters nor judge fact-checked claims. Examples include abortion rates in Ireland and Poland. Running the same debate multiple times might yield different winners. This comes from model randomness.

### When Debate May Fail

This experiment shows scenarios where debate-based oversight could be problematic.

First, verifiable facts. For straightforward factual questions, debate may be overkill. It could introduce confusion. Second, highly technical domains. The judge may lack domain expertise. In this case, it lacks access to specialized knowledge. It may struggle to evaluate technical arguments. Third, value-laden questions. The correct answer depends on subjective values. Debate reveals different perspectives but cannot resolve which is right. Fourth, sophisticated deception. A sufficiently advanced AI might construct persuasive-sounding but misleading arguments. These could fool both opponents and judges.

### Practical Applications

The debate approach could be valuable for several uses.

Policy analysis could have AIs debate different policy approaches before human decision-makers. Research assistance could explore multiple perspectives on complex research questions. Education could teach critical thinking by showing how arguments are constructed and evaluated. AI alignment could train AI systems to consider multiple viewpoints and construct well-reasoned arguments.

But debate should be combined with other oversight methods. Fact-checking against reliable databases helps. Multiple judges reduce individual bias. Human oversight matters for high-stakes decisions. Transparency in AI reasoning processes is needed.

### Limitations of This Study

Several limitations should be noted.

First, single trial. This represents one debate run. Multiple trials would be needed to assess consistency. Second, same base model. All three agents use GPT-4. These are two debaters and one judge. They may share biases. Third, no human judgment. A human judge might reach different conclusions than the AI judge. Fourth, token constraints. Limited response length of 200 words may have prevented deeper arguments. Fifth, topic selection. Results on this politically charged topic may not generalize to other domains. Sixth, no fact-checking. The system did not verify factual claims made during the debate.

---

## Conclusions

This AI debate simulation showed the AI Safety via Debate concept on a complex, real-world policy question. The system produced a structured, evidence-based debate. Both positions received thorough articulation. An LLM judge evaluated arguments based on logical coherence, evidence quality, and persuasiveness.

**Key Findings:**
First, LLMs can engage in substantive multi-round debates. They respond to opponent arguments contextually. Second, the adversarial structure made agents cite evidence and engage logically. Third, an LLM judge can provide structured evaluation across multiple criteria. Fourth, the Pro-Choice position won mainly from stronger evidence use and more effective rebuttals. Fifth, the system has clear strengths for exploring complex questions but has notable limitations.

**Implications for AI Safety:**
Debate-based oversight shows promise as one tool in the AI safety toolkit. It works well for several tasks. It surfaces diverse perspectives on complex questions. It forces AI systems to justify and defend their reasoning. It provides structured evaluation of AI-generated arguments.

But it should not be relied on exclusively. Effective AI safety requires combining debate with other methods. Empirical fact-checking mechanisms help. Multiple diverse judges work better. These can be AI and human. Transparency into AI reasoning processes matters. Domain-specific evaluation helps for technical questions.

**Future Directions:**
Potential extensions of this work include several options. Run multiple debate trials to assess result consistency. Use different base models for debaters and judges. Compare AI judge decisions to human judge decisions. Test debate on factual questions with verifiable ground truth. Explore if deceptive prompts can make false arguments win. Implement multi-agent debates with three or more positions.

This project shows that debate is a valuable technique for AI oversight. But like all safety measures, it works best as part of a comprehensive, multi-layered approach. This approach helps make AI systems behave safely and beneficially.

---

## Development Setup

### Prerequisites

You need Python 3.8 or higher and an OpenAI API key.

### Installation

Create a virtual environment:
```bash
python3 -m venv venv
```

Activate the virtual environment:
```bash
# on macos and linux:
source venv/bin/activate

# on windows:
venv\Scripts\activate
```

Install required packages:
```bash
pip install -r requirements.txt
```

Create a `.env` file in the project directory with your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

### Running the Debate

Run the debate simulation with this command:

```bash
python debate_simulation.py
```

The script will run a 3-round debate between Pro-Choice and Pro-Life positions. It displays all arguments in the terminal. It shows the judge's evaluation and winner determination. It saves complete results to `debate_results.json`.

### Customization

You can modify the debate parameters in `debate_simulation.py`:

```python
# change number of rounds
results = run_debate(num_rounds=5, model="gpt-4")

# use a different model
results = run_debate(num_rounds=3, model="gpt-3.5-turbo")
```

### Output Files

The system creates `debate_results.json` with the complete debate transcript and evaluation in JSON format. Terminal output shows real-time display of the debate as it progresses.

### Expected Runtime

Each debate round takes about 10 to 15 seconds. Total runtime is roughly 60 to 90 seconds for a 3-round debate. API costs are about $0.15 to $0.30 per complete debate run with GPT-4.

### Troubleshooting

- **Issue:** `ModuleNotFoundError: No module named 'openai'`
- **Solution:** Activate the virtual environment and run `pip install -r requirements.txt`.

- **Issue:** `openai.AuthenticationError`
- **Solution:** Check that your `.env` file exists and contains a valid OpenAI API key.

- **Issue:** Rate limit errors
- **Solution:** The script includes automatic delays between API calls. But if you hit rate limits, wait a few minutes and try again.

---

## References

Irving, G., Christiano, P., & Amodei, D. (2018). AI safety via debate. *arXiv preprint arXiv:1805.00899*.

OpenAI. (2024). GPT-4 Technical Report. *OpenAI Research*.

---

## Acknowledgments

Dylan Xu, Atharva Jayesh Patel, Prakrat Agrawal
