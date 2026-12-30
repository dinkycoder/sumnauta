# Course outline

Twelve lessons follow one system through three releases. Each lesson starts with something the last one left broken. You finish it by producing a piece of evidence, not by reading to the end.

Two threads run side by side: how private sector intelligence is done, and how an agent system is built and run.

## Release 1: one agent

It is quick to build, and it misses its own mistakes.

| | Lesson | Intelligence | Engineering | You finish with |
| --- | --- | --- | --- | --- |
| 1 | **Turn a vague request into a question** | Finding the decision, the date and who signs | An agent that must ask before it searches | An approved question for the plant director |
| 2 | **Tell a threat from a risk** | Rating threat, vulnerability and impact for one company | Tools that read company records, and output with a fixed shape | A rating where each part names its source |
| 3 | **What breaks when one agent works alone?** | Telling a sourced fact from a confident guess | Reading a full record of what the agent did | A marked-up brief with every bad claim found |
| 4 | **Write the test before the fix** | Deciding what a good answer looks like in advance | The 20 test questions, the answer key and a first score | A baseline that later releases must beat |

## Release 2: a team

A part stays only if it beats one agent on the same questions.

| | Lesson | Intelligence | Engineering | You finish with |
| --- | --- | --- | --- | --- |
| 5 | **Split the question, not the blame** | Planning collection: who looks for what, and where | A director and three researchers working at once | A plan with no gaps and no repeated work |
| 6 | **Let someone else check it** | Independent review, and counting repeats of one story once | A checker that sees claims and sources, never the writer's reasoning | A ruling on every claim, including one you disagree with |
| 7 | **Say how sure you are** | Words for likelihood, conflicting sources, and forecasts that can be scored | Saving each forecast with a date, then scoring it | A one-page brief whose doubts are easy to find |
| 8 | **Did the team earn its cost?** | Judging whether a product changed a decision | Removing one part at a time and testing again | A keep or remove decision for every part |

## Release 3: governed

People approve what matters, every step is logged, and you can stop everything at once.

| | Lesson | Intelligence | Engineering | You finish with |
| --- | --- | --- | --- | --- |
| 9 | **Decide what needs a person** | Who may sign, and what signing means | Four approval gates that hold until someone answers | A brief you approved, and one you sent back |
| 10 | **When a source attacks you** | Protecting your sources, plans and people from being read or steered | Limits on each agent's tools, tested with hostile pages | A stopped attack, with the log that proves it |
| 11 | **What you will not do** | Ethics, and what may be shared with other companies | Refusals and redaction built into the software | A refusal you can defend, and a version safe to share |
| 12 | **Run it on a bad day** | Keeping a small team useful in a crisis | Spending caps, the stop switch, and changing a model safely | A finished drill, and your own rules for running the system |

The four gates in lesson 9 come from NautaSum's operating blueprint: the question, any new source, anything naming a private person, and the final brief.

## How a lesson works

1. **A problem.** Something in Varrow's day goes wrong, or the last release fails in front of you.
2. **A first attempt.** You act before you are told the answer.
3. **The system's view.** You see what each agent read, did and spent.
4. **A change.** You alter one thing and run it again.
5. **Evidence.** You compare the results and record what you decided.

Failures are planted on purpose and always disclosed once you have had a try. A lesson never marks you wrong for a mistake that it hid from you.

## Where the ideas come from

*Private Sector Intelligence*, by Maria Robson-Morrow, Angela Miller Lewis and Lewis Sage-Passant, sets the subject. Only part of it can be read in preview, so this table shows how much of each lesson rests on the text and how much on the chapter's title and summary. **What is marked inferred is NautaSum's own material, written from the chapter's title, its summary and other published work. Do not take it as the authors' view.**

| Chapter | Used in lessons | Basis |
| --- | --- | --- |
| 1. Foundational concepts | 1, 2 | Mostly read, including the pages on risk and vague requests |
| 2. Leaving government habits behind | 1, 7 | Mostly read |
| 3. Historical origins | 11 | Inferred |
| 4. Backgrounds, roles and structures | 5 | First four pages read, the rest inferred |
| 5. The decision maker | 1, 7, 8 | Inferred |
| 6. From direction to dissemination | 1, 5, 7 | Inferred |
| 7. Insider risk | 10 | Inferred |
| 8. Cooperation between companies | 11 | Inferred |
| 9. Ethics | 9, 11 | Inferred |
| 10. Entering the profession | None. This course trains a founder, not a job seeker | Not used |
| 11. The future of the field | 12 | Inferred |

The book is due out in January 2027. Once you have a copy, the inferred lessons should be checked against it.

*Building the Agentic Enterprise*, by Jaroslav Pantsjoha, supplies the idea of growing one system from prototype to governed platform. Its running example does market research on Google Cloud. [The design decisions](decisions.md) show what changes here and why.
