# AI Quiz & Question Paper Generator

Connected n8n workflows turn a chapter, a lecture note or a staff policy into a question paper. AI picks the facts and writes multiple choice, true/false and short questions in English or Bangla. Code checks that the sentence behind every question really is in the text, rejects weak questions, and a second AI call solves the paper without seeing the answers to catch questions with two right options. Code then splits the marks so they add up exactly, spreads the answers over A, B, C and D, and builds Set A and Set B with an answer key, a print view and a CSV file. The result is a draft that a teacher should read before using it.

**Live web UI:** https://n8n.saizul.com/webhook/quiz-generator  
**n8n form version:** https://n8n.saizul.com/form/demo-quiz-generator  
**Case study:** https://saizul.com/project/?id=ai-quiz-generator

![Set A for the water cycle sample: MCQ, true/false and short questions with marks that add up to 20](screenshots/ui-paper.webp)

> **Note:** This public demo runs on free AI models (Groq gpt-oss and OpenRouter free models), so accuracy is limited. With paid, better models the output is much better.
>
> **নোট:** এই ডেমোতে ফ্রি AI মডেল ব্যবহার করা হয়েছে, তাই নির্ভুলতা সীমিত। পেইড ও উন্নত মডেল ব্যবহার করলে আউটপুট অনেক ভালো হবে।

## The problem

Teachers, coaching centres and training teams write new question papers all the time. Finding good facts in the chapter, inventing three believable wrong options, avoiding a key that is mostly B, making the marks add up and preparing a second set with a different order takes far longer than typing the questions. A general AI chatbot writes questions quickly, but it can ask about things that are not in the chapter, give two right options, repeat an answer letter and get the marks wrong.

## Architecture

```mermaid
flowchart LR
  S0["Chapter in<br/><small>English · Bangla</small>"]
  S1["Clean + mask<br/><small>sentences · contact details hidden</small>"]
  S2["SW1 · Pick facts<br/><small>AI copies a proof sentence</small>"]
  S3["Quote check<br/><small>code · must be in the text</small>"]
  S4["SW2 · Write questions<br/><small>AI · MCQ, true/false, short</small>"]
  S5["Guard<br/><small>code · options, support, repeats</small>"]
  S6["Blind solve<br/><small>AI · answers hidden</small>"]
  S7["Marks + Set A and B<br/><small>code · exact total, balanced key</small>"]
  S8["Explanations<br/><small>AI · numbers checked by code</small>"]
  S9["Question paper<br/><small>web UI · print · CSV · form</small>"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
  S5 --> S6
  S6 --> S7
  S7 --> S8
  S8 --> S9
  classDef ai fill:#eef0ff,stroke:#5e5ce6
  class S2 ai
  class S4 ai
  class S6 ai
  class S8 ai
```

| Entry point | URL | Returns |
|---|---|---|
| Custom web UI | `GET /webhook/quiz-generator` | HTML page (`ui/index.html`), served by a Respond to Webhook node |
| JSON API | `POST /webhook/quiz-generator-api` | JSON used by the web UI (CORS enabled, errors returned as `{ok:false,error}`) |
| n8n form | `/form/demo-quiz-generator` | Server-rendered result page (separate small workflow that calls the main one) |

### Example API call

```bash
curl -s -X POST https://n8n.saizul.com/webhook/quiz-generator-api -H 'Content-Type: application/json' \
  -d @chapter.json
```

`chapter.json` holds the text and the settings:

```json
{"text": "Your chapter, at least 250 characters and five full sentences...", "title": "Chapter test", "level": "Class 6",
 "org": "Demo Learning Centre (fictional)", "mcq": 6, "tf": 3, "short": 2, "marks": 20, "difficulty": "Balanced"}
```

## Workflows (5)

| File | Workflow | What it does |
|---|---|---|
| `workflows/sub1-facts.json` | CS-Q · Quiz · 1 Facts (AI) + quote check (code) | A fast free model picks testable facts and copies the sentence that proves each one. Code searches for that sentence in the original text and removes the fact when it is not there. When too few facts survive, code adds whole sentences from the chapter. |
| `workflows/sub2-questions.json` | CS-Q · Quiz · 2 Questions (AI) + guard (code) + blind check (AI) | The free LLM writes a few more questions than needed, each tied to one proof sentence. Code rejects repeated options, wrong options that also appear in the proof sentence, answers whose words or numbers are not in it, questions that give the answer away and false statements whose changed detail cannot be shown. A second AI call then solves the questions without the answers; when it finds two right options or chooses another answer, the question is dropped. Code picks the difficulty mix and fills a gap with a simple fill-in question. |
| `workflows/sub3-paper.json` | CS-Q · Quiz · 3 Paper, marks, sets A/B, CSV (code) + explanations (AI) | Code splits the total into whole or half marks that add up exactly, shuffles the options so A, B, C and D are used evenly with no letter three times in a row, builds Set A and Set B with a different question and option order, and creates the answer key and a spreadsheet-safe CSV. The free LLM writes one short explanation per answer; an explanation with a new number is replaced by the proof sentence. |
| `workflows/main.json` | CASE · AI Quiz & Question Paper Generator (public demo · main) | Serves the custom web UI (GET) and its JSON API (POST) from one workflow, and is also called by the form entry workflow. Splits the text into sentences, detects English or Bangla, masks phone numbers, emails and links before any AI call, checks the question counts and marks, applies an hourly and daily rate limit, calls the three sub-workflows and reports any failed step as a friendly error. |
| `workflows/form-entry.json` | CS-Q · Quiz · Form entry (public n8n form) | A small public n8n form workflow that sends the chapter to the main workflow and shows the result page. It is separate because n8n does not allow a Form Trigger and Respond to Webhook nodes in one workflow. |

## What code decides (not the AI)

| Step | Rule in code |
|---|---|
| Quote check | The proof sentence of every fact must be found in the submitted text; otherwise the fact is removed |
| MCQ options | Four different options, no all/none of the above, no wrong option that is also in the proof sentence |
| Answer support | At least 60% of the content words of the answer, and every number in it, must be in the proof sentence |
| False statements | The changed detail must be in the statement and not in the proof sentence, and the original detail the other way round |
| Repeats | No question that gives its answer away, no two near-identical questions on the same sentence |
| Blind solve | A second AI call solves the questions without the answers; two right options or another answer means the question is dropped |
| Difficulty mix | Easy 60/30/10, Balanced 40/40/20, Hard 20/40/40 (easy/medium/hard), as far as the available questions allow; the labels come from the AI |
| Marks | Split in half-mark steps, equal inside a section when possible, always equal to the requested total |
| Answer letters | A, B, C and D differ by at most one, and no letter is right three times in a row |
| Set B | Different question order inside each section and newly shuffled options, with its own key |
| Explanations | A number that is not in the proof sentence, question or answer means the sentence itself is shown instead |
| CSV | UTF-8, every cell quoted, cells that start with = + - or @ are made safe for spreadsheets |

These are structural checks. They do not judge whether a question is good, fair or fits a syllabus, so a teacher should read every paper.

The sample chapters were written for this demo; the shop and the town in them are **fictional**.

### Workflow diagrams (rendered from the workflow JSON)

**Main workflow, diagram rendered from the workflow JSON: web UI and JSON API entry points, validation, rate limit and three sub-workflow calls**

![Main workflow, diagram rendered from the workflow JSON: web UI and JSON API entry points, validation, rate limit and three sub-workflow calls](screenshots/wf-main.webp)

**Sub-workflow 1, diagram rendered from the workflow JSON: AI picks facts, code checks every quote**

![Sub-workflow 1, diagram rendered from the workflow JSON: AI picks facts, code checks every quote](screenshots/wf-sub1-facts.webp)

**Sub-workflow 2, diagram rendered from the workflow JSON: questions by AI, guard in code, blind solve by a second AI call, difficulty mix in code**

![Sub-workflow 2, diagram rendered from the workflow JSON: questions by AI, guard in code, blind solve by a second AI call, difficulty mix in code](screenshots/wf-sub2-questions.webp)

**Sub-workflow 3, diagram rendered from the workflow JSON: marks and sets in code, explanations by AI, final checks and CSV in code**

![Sub-workflow 3, diagram rendered from the workflow JSON: marks and sets in code, explanations by AI, final checks and CSV in code](screenshots/wf-sub3-paper.webp)

**Form entry workflow, diagram rendered from the workflow JSON: public n8n form that calls the main pipeline**

![Form entry workflow, diagram rendered from the workflow JSON: public n8n form that calls the main pipeline](screenshots/wf-form.webp)

### More screenshots

**Answer key for both sets with the right letter in each set and a short explanation**

![Answer key for both sets with the right letter in each set and a short explanation](screenshots/ui-key.webp)

**Bangla question paper about photosynthesis with the answers shown**

![Bangla question paper about photosynthesis with the answers shown](screenshots/ui-bangla.webp)

**Checks done in code: exact marks, proof sentences, one marked answer, even answer letters**

![Checks done in code: exact marks, proof sentences, one marked answer, even answer letters](screenshots/ui-checks.webp)

**Source map: the highlighted sentences are the proof for the question numbers next to them**

![Source map: the highlighted sentences are the proof for the question numbers next to them](screenshots/ui-source.webp)

**Questions rejected in the Bangla run, with the reason for each one**

![Questions rejected in the Bangla run, with the reason for each one](screenshots/ui-rejected.webp)

**Set B of a staff quiz about a fictional shop's return policy, with the answers shown**

![Set B of a staff quiz about a fictional shop's return policy, with the answers shown](screenshots/ui-setb.webp)

**Printed question paper with name and roll lines**

![Printed question paper with name and roll lines](screenshots/ui-print.webp)

**Custom web UI served by the n8n workflow itself, with four sample texts**

![Custom web UI served by the n8n workflow itself, with four sample texts](screenshots/ui-input.webp)

## Try the demo

1. Open the quiz generator and pick a sample: the water cycle in English, photosynthesis in Bangla, a fictional shop's return policy or a fictional town history (or paste your own text).
2. Choose the number of MCQ, true/false and short questions, the total marks and the difficulty, then press Make the question paper. In my tests most runs took 5 to 25 seconds; a large paper took 75 seconds when the free models were busy.
3. Switch between Set A and Set B, show or hide the answers and read the checks that code ran.
4. See which sentences of the chapter were used and which questions were rejected, with the reason.
5. Print a set or the answer key, or download the CSV for a spreadsheet.

## What it changes

- A chapter becomes two question sets, an answer key and a CSV in one run
- Every question carries the sentence from your own text that supports the answer
- Marks always add up to the total and the right answers are spread evenly, because code does both
- Questions with two right options are often caught by a second AI call that does not see the answers, before the teacher reads the draft
- In production: chapters from Google Drive, the paper as Google Docs or PDF, a question bank in a database and an approval step for the teacher

## Run it on your own n8n

1. Create two credentials in n8n: **Groq** (free key from console.groq.com) and **OpenRouter** (free key from openrouter.ai). Only free models are used: Groq `openai/gpt-oss-120b` and `openai/gpt-oss-20b`, with OpenRouter `:free` NVIDIA Nemotron as the automatic fallback.
2. Import the JSON files from `workflows/` in this order:
   - `workflows/sub1-facts.json` — CS-Q · Quiz · 1 Facts (AI) + quote check (code)
   - `workflows/sub2-questions.json` — CS-Q · Quiz · 2 Questions (AI) + guard (code) + blind check (AI)
   - `workflows/sub3-paper.json` — CS-Q · Quiz · 3 Paper, marks, sets A/B, CSV (code) + explanations (AI)
   - `workflows/main.json` — CASE · AI Quiz & Question Paper Generator (public demo · main)
   - `workflows/form-entry.json` — CS-Q · Quiz · Form entry (public n8n form)
3. Open every HTTP Request node and select your Groq or OpenRouter credential (the files contain placeholders, never keys).
4. In the main workflow point each *Execute Workflow* node to the imported sub-workflow, and in the form entry point it to the main workflow (n8n gives imported workflows new ids).
5. In the *Serve the web UI* node change the `API` constant inside the HTML to your own `/webhook/quiz-generator-api` address (or regenerate from `generator/`).
6. Publish the sub-workflows, then the main workflow and the form entry, and open `https://YOUR-N8N/webhook/quiz-generator`.

For production, put a Google Drive or upload trigger in front of the main workflow, save approved questions to a question bank and keep a teacher's approval before a paper is printed.

Every public entry point has an hourly and daily rate limit, validates its input and masks phone numbers, emails and links before any AI call. The rest of the text is sent to the AI provider, so do not submit private or copyrighted material you may not use.

## FAQ

**Can the quiz generator make questions in Bangla?**  
Yes. Paste a Bangla chapter and the questions, options, headings and explanations come back in Bangla script, with ক, খ, গ, ঘ as option letters. English text gives an English paper.

**Does it invent facts that are not in my chapter?**  
Each question must point to a sentence that code finds in your text, and the words and numbers of the right answer are compared with that sentence. This prevents most invented answers, but it is a word check and not an understanding of the subject, so a teacher should read the paper.

**How does it stop a question from having two right answers?**  
Code removes a wrong option that is also in the proof sentence, and a second AI call solves the question without the answer. In my Bangla tests this removed a question about leaf pores that offered both the Bangla and the English name. It does not catch every case.

**Do the marks always add up?**  
Yes. Code works in half marks and divides the total you enter, for example 6 MCQs of 1.5, 3 true/false of 1 and 2 short questions of 4 for a 20-mark paper. The sum is checked again for both sets.

**Can I use a textbook chapter?**  
Only paste text that you are allowed to use. The demo reads up to 5,000 characters at a time, hides phone numbers, emails and links from the AI and sends the rest to free AI providers, so do not paste private material.

**What happens when the free AI models are busy?**  
The workflow retries, then switches to a second free provider. If both fail, code writes simple fill-in, true/false and recall questions from the sentences, and the page says so.

## Built by

Saizul Amin — AI agent and automation developer, Dhaka, Bangladesh. Want this connected to your real systems? https://saizul.com/ai-automation-services/ · https://saizul.com/contact/

More live demos: https://saizul.com/ai-automation-projects/

License: MIT
