# 🎙️ Interview Evaluation Guide

### Private · Local · Offline · Powered by Ollama + Mistral / Llama

---

> **Privacy First:** Everything in this guide runs 100% on your local machine.
> No internet. No cloud. No data leakage. Your transcript never leaves your computer.

---

## 📋 Before You Begin

### Setup Requirements

| Requirement          | Details                                            |
| -------------------- | -------------------------------------------------- |
| **Tool**       | [Ollama](https://ollama.ai) installed on your machine |
| **AI Model**   | `ollama pull mistral` or `ollama pull llama2`  |
| **Transcript** | Saved as `transcript.txt` on your computer       |
| **Internet**   | ❌ Not required after model download               |

### How to Run Any Evaluation

```bash
# Step 1 — Start your local AI
ollama run mistral

# Step 2 — Paste any prompt from this guide
# Step 3 — Replace [PASTE TRANSCRIPT] with your transcript.txt content
# Step 4 — Press Enter and wait for analysis
# Step 5 — Save your results to a local file
```

---

> ### ⚠️ Applicability Notice
>
> **Not every evaluation applies to every interview candidate.**
> Each section clearly states **when to use it** and **when to skip it**.
> If a section is marked 🚫 **NOT APPLICABLE**, skip it — running it will produce meaningless results.
> There is no benefit in evaluating a soft-skills-only interview against technical criteria. Be honest about what the interview was.

---

## 📁 Your Single Transcript File

All prompts in this guide use **one transcript file**. Prepare it correctly for best results.

### Ideal Transcript Format

```
Interviewer: [Question or statement]
Candidate:   [Response]

Interviewer: [Next question]
Candidate:   [Response]
```

### If Your Transcript Has No Speaker Labels

Add this instruction at the top of every prompt:

```
Note: This transcript has no speaker labels.
Infer the interviewer vs candidate based on context.
Questions are typically from the interviewer, answers from the candidate.
```

include conversational fillers and their count in the conversation, greetings, or explanations.

---

---

## EVALUATION 1 — Candidate Quality Assessment

**🟢 ALWAYS APPLICABLE**
This is the core evaluation. Run this for every interview, no exceptions.

**When to skip:** Never. If you ran an interview, this applies.

---

```
You are an expert hiring manager with 15+ years of experience.
Analyze the following interview transcript and provide a structured candidate assessment.

Evaluate the candidate on each dimension below.
Be direct, specific, and cite evidence from the transcript for every rating.
If there is not enough information in the transcript to rate a dimension, say:
"INSUFFICIENT DATA — this was not covered in the interview."

Format your response exactly as shown:

====================================================
CANDIDATE QUALITY ASSESSMENT
====================================================

TECHNICAL KNOWLEDGE: [rating 1-10]
Evidence: [Direct examples from transcript]

COMMUNICATION SKILLS: [rating 1-10]
Evidence: [How clearly they explained concepts]

PROBLEM-SOLVING APPROACH: [rating 1-10]
Evidence: [How they approached problems]

EXPERIENCE LEVEL: [Junior / Mid / Senior / Staff]
Reasoning: [What in the transcript led to this conclusion]

ENTHUSIASM & ENGAGEMENT: [rating 1-10]
Evidence: [Specific indicators]

RED FLAGS:
- [Flag 1 with evidence, or write NONE if none found]
- [Flag 2 if applicable]

TOP 3 STRENGTHS:
1. [Strength + evidence]
2. [Strength + evidence]
3. [Strength + evidence]

OVERALL FIT SCORE: [rating out of 10]
RECOMMENDATION: [Hire / Maybe / No Hire]
REASONING: [1-2 sentences justifying recommendation]

====================================================

TRANSCRIPT:
[PASTE TRANSCRIPT HERE]
```

---

## EVALUATION 2 — Interview Process Quality

**🟡 SITUATIONALLY APPLICABLE**
Use this when you want to improve your interviewing process, train interviewers, or audit how well the interview was conducted.

**When to skip:**
🚫 Skip if you are only evaluating the candidate, not the process.
🚫 Skip if the interview was unstructured or informal (e.g., a casual intro call — this evaluation will produce low scores that are meaningless in that context).

---

```
You are an interview process auditor and talent acquisition expert.
Analyze this interview transcript and evaluate the QUALITY OF THE INTERVIEW ITSELF —
not the candidate, but how well the interview was conducted by the interviewer.

Be critical and honest. If the interview was poorly structured, say so clearly.
If a dimension cannot be assessed from the transcript, say:
"CANNOT ASSESS — insufficient evidence in transcript."

Format your response exactly as shown:

====================================================
INTERVIEW PROCESS QUALITY ASSESSMENT
====================================================

INTERVIEW STRUCTURE: [rating 1-10]
Assessment: [Was the interview organized? Did it have a logical flow?]

QUESTION QUALITY: [rating 1-10]
Assessment: [Were questions clear, specific, and relevant to the role?]
Best questions asked: [List 1-3]
Weak or vague questions: [List if any]

FOLLOW-UP DEPTH: [rating 1-10]
Assessment: [Did the interviewer probe deeper or accept surface answers?]

TIME MANAGEMENT: [rating 1-10]
Assessment: [Was time used effectively? Rushed or thorough?]

CANDIDATE ENGAGEMENT: [rating 1-10]
Assessment: [Did the interviewer make the candidate feel comfortable?]

TECHNICAL COVERAGE: [rating 1-10]
Topics covered: [List]
Topics NOT covered that should have been: [List]

BEHAVIORAL ASSESSMENT: [rating 1-10]
Assessment: [Were behavioral/situational questions asked?]
Examples: [List behavioral questions that were asked]

MISSING AREAS:
- [Topic 1 that was not addressed]
- [Topic 2 that was not addressed]

RECOMMENDATIONS FOR NEXT INTERVIEW:
- [Improvement 1]
- [Improvement 2]
- [Improvement 3]

OVERALL INTERVIEW QUALITY: [rating 1-10]

====================================================

TRANSCRIPT:
[PASTE TRANSCRIPT HERE]
```

---

## EVALUATION 3 — Technical Skills Deep-Dive

**🟡 SITUATIONALLY APPLICABLE**
Use this for engineering, data, product, or any role requiring technical knowledge.

**When to skip:**
🚫 **NOT APPLICABLE** for purely non-technical roles such as sales, HR, customer service, executive leadership, or creative roles where technical depth was never expected or tested.
🚫 Skip if the interview transcript contains no technical questions or discussions whatsoever.
Running this on a non-technical interview will produce a falsely low score that means nothing.

---

```
You are a senior technical hiring manager and software architect.
Analyze this technical interview transcript and provide a detailed technical assessment.

Rate each dimension based ONLY on what was discussed in the transcript.
If a technical area was not covered in the interview, clearly state:
"NOT TESTED IN THIS INTERVIEW" — do not penalize the candidate for gaps the interviewer created.

Format your response exactly as shown:

====================================================
TECHNICAL SKILLS ASSESSMENT
====================================================

CORE CONCEPTS UNDERSTANDING: [rating 1-10]
Evidence: [Which concepts they understood well, with examples]

PROBLEM-SOLVING APPROACH: [rating 1-10]
Evidence: [How did they approach technical problems?]

CODE QUALITY AWARENESS: [rating 1-10]
Evidence: [Do they understand clean code, testing, best practices?]
NOT TESTED IN THIS INTERVIEW: [if applicable]

SYSTEM DESIGN THINKING: [rating 1-10]
Evidence: [Can they think about architecture and scalability?]
NOT TESTED IN THIS INTERVIEW: [if applicable]

TRADE-OFF ANALYSIS: [rating 1-10]
Evidence: [Do they understand pros/cons of different approaches?]

DEBUGGING & TROUBLESHOOTING: [rating 1-10]
Evidence: [How did they handle problem scenarios?]
NOT TESTED IN THIS INTERVIEW: [if applicable]

FRAMEWORKS & TOOLS MENTIONED:
- [List all technologies, languages, frameworks referenced]

KNOWLEDGE GAPS IDENTIFIED:
- [Area of weakness with evidence]
- [Area of weakness with evidence]

HONEST UNKNOWNS:
- [Things they openly admitted not knowing — this is a positive sign]

TECHNICAL LEVEL: [Junior / Mid / Senior / Staff / Principal]
Reasoning: [What in the transcript supports this level?]

RECOMMENDATION: [Strong technical fit / Adequate / Not technical enough for role]

====================================================

TRANSCRIPT:
[PASTE TRANSCRIPT HERE]
```

---

## EVALUATION 4 — Communication & Soft Skills

**🟢 ALMOST ALWAYS APPLICABLE**
Relevant for nearly every role. Communication skills matter whether the role is technical, managerial, creative, or operational.

**When to skip:**
🚫 Skip only if the interview was extremely short (under 10 minutes) — there is not enough data to assess soft skills meaningfully.
🚫 Skip for purely screening calls focused only on availability, salary, and logistics.

---

```
You are an organizational psychologist and communication expert.
Analyze the soft skills and communication style demonstrated in this interview transcript.
Focus on interpersonal dynamics, self-awareness, and communication quality — not technical skills.

Be specific. Cite examples from the transcript.
If a soft skill dimension cannot be assessed, state: "INSUFFICIENT DATA."

Format your response exactly as shown:

====================================================
COMMUNICATION & SOFT SKILLS ASSESSMENT
====================================================

CLARITY OF EXPLANATION: [rating 1-10]
Evidence: [How clearly did they explain ideas?]

LISTENING SKILLS: [rating 1-10]
Evidence: [Did they answer what was actually asked, or drift?]
Notable moments: [Where they listened well or missed the point]

CONFIDENCE LEVEL: [Hesitant / Balanced / Confident / Overconfident]
Evidence: [Specific indicators — language used, pauses, corrections]

TEAMWORK & COLLABORATION: [rating 1-10]
Evidence: [Did they speak positively about teams? Use "we" vs "I"?]

CURIOSITY & INTELLECTUAL ENGAGEMENT: [rating 1-10]
Evidence: [Did they ask thoughtful questions? Show genuine interest?]

SELF-AWARENESS & HONESTY: [rating 1-10]
Evidence: [How did they handle gaps in knowledge? Defensive or open?]

STORYTELLING & ARTICULATION: [rating 1-10]
Evidence: [Quality of examples and stories they provided]

STRESS & PRESSURE RESPONSE: [rating 1-10]
Evidence: [How did they handle difficult or unexpected questions?]

EMOTIONAL INTELLIGENCE SIGNALS:
- [Positive EQ indicators found in transcript]
- [Negative EQ indicators if any]

CULTURAL FIT SIGNALS:
- [Indicators of how they might fit a team environment]

OVERALL COMMUNICATION RATING: [rating 1-10]
RECOMMENDATION: [Strong culture fit / Adequate / Likely poor fit — explain why]

====================================================

TRANSCRIPT:
[PASTE TRANSCRIPT HERE]
```

---

EVALUATION 5 — Red Flags & Green Flags

**🟢 ALWAYS APPLICABLE**
Run this for every interview. Quick to run. High value. Often reveals things missed in other evaluations.

**When to skip:** Never.

---

```
You are a risk-aware talent evaluator. Your job is to identify both positive
and concerning signals in this interview transcript with complete honesty.

Do not soften red flags to be polite.
Do not inflate green flags to seem encouraging.
Be specific. Cite the exact part of the transcript that raised the flag.

Format your response exactly as shown:

====================================================
RED FLAGS & GREEN FLAGS ANALYSIS
====================================================

🟢 GREEN FLAGS (Positive Indicators):
[List each one. If none, write: NO GREEN FLAGS IDENTIFIED]

Example format:
✅ [Flag] — "[Quote or paraphrase from transcript]"
✅ [Flag] — "[Quote or paraphrase from transcript]"

🔴 RED FLAGS (Concerning Indicators):
[List each one. If none, write: NO RED FLAGS IDENTIFIED]

Example format:
⚠️  [Flag] — "[Quote or paraphrase from transcript]"
⚠️  [Flag] — "[Quote or paraphrase from transcript]"

----------------------------------------------------
SEVERITY BREAKDOWN:
----------------------------------------------------

🔴 CRITICAL Red Flags (Deal-breakers):
- [List or write: NONE]

🟠 MODERATE Red Flags (Concerning, investigate further):
- [List or write: NONE]

🟡 MINOR Red Flags (Note but not disqualifying):
- [List or write: NONE]

----------------------------------------------------
OVERALL RISK ASSESSMENT: [Low / Medium / High / Critical]

REASONING:
[2-3 sentences explaining your overall risk level]

FINAL RECOMMENDATION: [Strong Hire / Hire / Proceed with Caution / Pass / Hard Pass]

====================================================

TRANSCRIPT:
[PASTE TRANSCRIPT HERE]
```

---

## EVALUATION 6 — Behavioral & Situational Assessment

**🟡 SITUATIONALLY APPLICABLE**
Use when the interview included behavioral questions (e.g., "Tell me about a time when...").

**When to skip:**
🚫 **NOT APPLICABLE** if the interview contained no behavioral or situational questions.
🚫 Skip for purely technical coding interviews with no behavioral component.
Running this on an interview with no behavioral questions will produce fabricated results — don't do it.

---

```
You are a behavioral interview specialist trained in the STAR method
(Situation, Task, Action, Result).
Analyze this transcript for behavioral and situational responses.

For each behavioral question asked, evaluate how well the candidate
structured their answer using the STAR method.

If NO behavioral questions were asked in this interview, state clearly:
"THIS EVALUATION IS NOT APPLICABLE — No behavioral questions were present
in the transcript. Recommend adding behavioral questions to future interviews."

Format your response exactly as shown:

====================================================
BEHAVIORAL & SITUATIONAL ASSESSMENT
====================================================

BEHAVIORAL QUESTIONS IDENTIFIED:
1. "[Question 1 asked by interviewer]"
2. "[Question 2 asked by interviewer]"
(List all found, or state: NONE FOUND)

----------------------------------------------------
STAR METHOD ANALYSIS (per question):
----------------------------------------------------

Question 1: "[Question]"
Situation Clarity:    [Clear / Vague / Missing]
Task Defined:         [Clear / Vague / Missing]
Action Described:     [Detailed / Surface / Missing]
Result Mentioned:     [Specific / General / Missing]
Overall STAR Score:   [rating 1-10]
Comments:             [Specific feedback]

Question 2: "[Question]"
[Repeat format above]

----------------------------------------------------
BEHAVIORAL PATTERNS OBSERVED:
- [Recurring positive pattern with example]
- [Recurring concern with example]

LEADERSHIP INDICATORS: [rating 1-10 or NOT ASSESSED]
OWNERSHIP & ACCOUNTABILITY: [rating 1-10]
CONFLICT RESOLUTION STYLE: [Description or NOT ASSESSED]
ADAPTABILITY: [rating 1-10]
DECISION MAKING: [rating 1-10 or NOT ASSESSED]

BEHAVIORAL OVERALL SCORE: [rating 1-10]
RECOMMENDATION: [Strong / Adequate / Weak behavioral profile]

====================================================

TRANSCRIPT:
[PASTE TRANSCRIPT HERE]
```

---

---

## EVALUATION 7 — Role-Specific Assessment

**🟡 ALWAYS APPLICABLE BUT REQUIRES CUSTOMIZATION**
This evaluation requires you to fill in your role type before using.

**When to skip:**
🚫 Do not run this with the placeholder text unfilled. If you forget to customize it, the output will be generic and unreliable.

---

```
You are a domain expert and hiring specialist for [YOUR ROLE TYPE — e.g., Sales / Engineering / Design / Finance / Marketing / Operations / HR / Legal].

Evaluate the candidate specifically for the role of [JOB TITLE].
The required skills for this role are: [LIST 3-5 KEY SKILLS].

Only evaluate what was actually discussed in the transcript.
If a required skill was never tested or mentioned, state:
"NOT ASSESSED — This was not covered in the interview."
Do not penalize the candidate for what the interviewer didn't ask.

Format your response exactly as shown:

====================================================
ROLE-SPECIFIC ASSESSMENT: [YOUR ROLE TYPE]
====================================================

DOMAIN EXPERTISE: [rating 1-10]
Evidence: [What they demonstrated, with examples]
NOT ASSESSED: [Any key domain areas not tested]

RELEVANT EXPERIENCE MATCH: [rating 1-10]
Evidence: [Real examples they gave, relevant to this role]

REQUIRED SKILLS MATCH:
✅ [Skill 1]: [Present / Partially Present / Missing / Not Tested]
✅ [Skill 2]: [Present / Partially Present / Missing / Not Tested]
✅ [Skill 3]: [Present / Partially Present / Missing / Not Tested]
✅ [Skill 4]: [Present / Partially Present / Missing / Not Tested]
✅ [Skill 5]: [Present / Partially Present / Missing / Not Tested]

INDUSTRY KNOWLEDGE: [rating 1-10]
Evidence: [Market/industry awareness they demonstrated]

ROLE-SPECIFIC STRENGTHS:
- [Strength 1 relevant to this specific role]
- [Strength 2]
- [Strength 3]

ROLE-SPECIFIC WEAKNESSES:
- [Weakness 1 with evidence]
- [Weakness 2 with evidence]

READINESS FOR ROLE: [Not Ready / Trainable / Ready / Over-Qualified]
Reasoning: [Why?]

OVERALL ROLE FIT: [rating 1-10]
RECOMMENDATION: [Strong Yes / Yes / Maybe / No]

====================================================

TRANSCRIPT:
[PASTE TRANSCRIPT HERE]
```

---

---

## EVALUATION 8 — Culture & Values Alignment

**🟡 SITUATIONALLY APPLICABLE**
Use when your organization has clearly defined values or culture expectations.

**When to skip:**
🚫 **NOT APPLICABLE** if your company has no defined values or culture framework.
🚫 Skip if the interview was purely a technical screen with no culture-related discussion.
🚫 Do not use this evaluation to enforce subjective bias — "culture fit" must be based on values alignment, not personal similarity. If used incorrectly, this evaluation can introduce bias. Use with care.

---

```
You are a culture and values alignment specialist.
Analyze this interview transcript for alignment with organizational values.

Our company values are: [LIST YOUR COMPANY VALUES — e.g., Ownership, Transparency, Customer-First, Innovation, Respect]

Evaluate how the candidate's responses, stories, and behavior in this interview
align or conflict with each value.

If a value cannot be assessed from the transcript, state:
"NOT ASSESSABLE — This value was not surfaced in the interview."

Format your response exactly as shown:

====================================================
CULTURE & VALUES ALIGNMENT ASSESSMENT
====================================================

VALUE ALIGNMENT ANALYSIS:

[Value 1 — e.g., Ownership]:
Alignment: [Strong / Moderate / Weak / Conflicting / Not Assessable]
Evidence: [What they said that supports this]
Concern (if any): [What raised doubt about alignment]

[Value 2]:
Alignment: [Strong / Moderate / Weak / Conflicting / Not Assessable]
Evidence: [...]
Concern (if any): [...]

[Repeat for each company value]

----------------------------------------------------
OVERALL VALUES ALIGNMENT: [rating 1-10]

CULTURE STRENGTHS:
- [Where they clearly align with your culture]

CULTURE CONCERNS:
- [Where they might clash or conflict]
- [Or write: NO CONCERNS IDENTIFIED]

DIVERSITY OF THOUGHT:
Note: Culture fit should NOT mean "similar to us." 
Does this candidate bring a valuable perspective that adds to your culture, 
rather than simply mirroring it? [Assessment]

FINAL CULTURE RECOMMENDATION: [Strong Fit / Good Fit / Uncertain / Likely Poor Fit]

====================================================

TRANSCRIPT:
[PASTE TRANSCRIPT HERE]
```

---

---

## 🏁 FINAL SUMMARY — Comprehensive Hiring Recommendation

**Run this AFTER completing the evaluations that apply to your interview.**
Paste the results from each applicable evaluation below the prompt.

---

```
You are a senior hiring committee decision maker.
Below are the results of multiple structured evaluations of the same interview transcript.
Synthesize all findings into a final comprehensive hiring recommendation.

Be decisive. A clear recommendation helps the hiring process.
If the data is genuinely ambiguous, say so clearly and recommend a specific next step.

Format your response exactly as shown:

====================================================
FINAL HIRING RECOMMENDATION
====================================================

CANDIDATE SNAPSHOT:
[2-3 sentence summary of who this candidate is based on all evaluations]

CONSOLIDATED SCORES:
| Evaluation Area         | Score     | Notes                  |
|-------------------------|-----------|------------------------|
| Candidate Quality       | [x/10]    | [brief note]           |
| Technical Skills        | [x/10]    | [or: NOT APPLICABLE]   |
| Communication/Soft      | [x/10]    | [brief note]           |
| Behavioral Assessment   | [x/10]    | [or: NOT APPLICABLE]   |
| Role-Specific Fit       | [x/10]    | [brief note]           |
| Culture Alignment       | [x/10]    | [or: NOT APPLICABLE]   |
| Interview Process       | [x/10]    | [note quality of data] |

WEIGHTED AVERAGE: [x/10]
(Note: Evaluations marked NOT APPLICABLE are excluded from average)

----------------------------------------------------
KEY STRENGTHS (Top 3):
1. [Most important strength with evidence]
2. [Second strength with evidence]
3. [Third strength with evidence]

CRITICAL CONCERNS:
- [Most important concern — or write: NO CRITICAL CONCERNS]
- [Second concern if any]

UNANSWERED QUESTIONS:
- [Things not covered in this interview that still need assessment]
- [Or write: NONE — interview was comprehensive]

----------------------------------------------------
FINAL DECISION:

🟢 STRONG HIRE     — Clear yes across all evaluated dimensions
🔵 HIRE            — Positive overall with minor reservations
🟡 MAYBE           — Mixed signals, recommend a follow-up interview
🟠 PASS            — Does not meet requirements for this role
🔴 HARD PASS       — Significant red flags, do not proceed

DECISION: [Choose one from above]

CONFIDENCE LEVEL: [Very High / High / Medium / Low]

IF MEDIUM OR LOW CONFIDENCE — explain why and what additional data is needed.

----------------------------------------------------
NEXT STEPS:
- [If Strong Hire/Hire: Specific action — e.g., move to offer stage]
- [If Maybe: Specific follow-up questions or next interview focus areas]
- [If Pass/Hard Pass: Brief explanation for records]

FOLLOW-UP INTERVIEW QUESTIONS (if needed):
1. [Question to clarify Concern 1]
2. [Question to clarify Concern 2]
3. [Question to assess untested area]

====================================================

[PASTE ALL EVALUATION RESULTS HERE]
```

---

## 📊 Quick Reference — Which Evaluations to Run

| Your Scenario                          | Run These Evaluations          |
| -------------------------------------- | ------------------------------ |
| **Quick screen (10 min)**        | #1 + #5                        |
| **Standard hiring decision**     | #1 + #4 + #5 + #7              |
| **Technical role**               | #1 + #3 + #5 + #7              |
| **Leadership / management role** | #1 + #4 + #6 + #7 + #8         |
| **Culture-sensitive hire**       | #1 + #4 + #5 + #8              |
| **Full comprehensive review**    | All applicable + Final Summary |
| **Audit your interview process** | #2 only                        |

---

## 🚫 Applicability Summary

| Evaluation           | Always Run?              | Skip When...                            |
| -------------------- | ------------------------ | --------------------------------------- |
| #1 Candidate Quality | ✅ Yes                   | Never                                   |
| #2 Interview Process | 🔄 Optional              | Only evaluating candidate               |
| #3 Technical Skills  | ⚠️ Conditional         | **Non-technical roles**           |
| #4 Soft Skills       | ✅ Almost always         | Very short screening calls              |
| #5 Red & Green Flags | ✅ Yes                   | Never                                   |
| #6 Behavioral        | ⚠️ Conditional         | **No behavioral questions asked** |
| #7 Role-Specific     | ✅ Yes (customize first) | If not customized                       |
| #8 Culture Alignment | ⚠️ Conditional         | **No defined company values**     |
| Final Summary        | ✅ Yes                   | Before running other evals              |

---

## 🔒 Privacy Guarantee

```
Your Machine
    │
    ├── transcript.txt        ← stays here
    ├── Ollama (Mistral)      ← runs here
    ├── All prompts           ← run here
    └── All results           ← saved here

Internet Connection Required: ❌ NONE
Data Sent to Cloud:           ❌ NONE
Third-Party Access:           ❌ NONE
Your Data Stays Private:      ✅ ALWAYS
```

---

*Guide Version 1.0 · Runs locally with Ollama + Mistral or Llama · No internet required*
