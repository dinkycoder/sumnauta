# Design decisions

*Building the Agentic Enterprise* ends with a register of 15 decisions behind its running example, MREP (pages 700 to 707). MREP does market research for an invented firm, on Google Cloud. This register takes the same 15 in the same order and answers them again for private sector intelligence, on AWS, for a course with one learner. Five more follow that MREP did not need.

AWS facts were checked against AWS documentation on 30 December 2026. Nothing has been built, so every cost here is an estimate.

## The short version

1. **Each release adds only what the last one proved it needed.** Release 1 is one agent and plain code. Managed services arrive when a lesson has shown what they fix.
2. **Agents propose, code enforces.** Limits on tools, spending and approval sit outside the model, where a clever web page cannot argue with them.
3. **The checker can stop a brief, and only a person can release one.**
4. **When a control cannot be read, the system stops.**

## The 15 decisions, answered again

| # | Decision | MREP | SumNauta | Release |
| --- | --- | --- | --- | --- |
| 1 | Where agents run | Google's managed agent runtime | A small loop we write ourselves, hosted on Amazon Bedrock AgentCore Runtime | 1 |
| 2 | Who directs the work | A supervising agent, plus workflows for overnight jobs | Ordinary code runs the steps. AWS Step Functions takes over when a person must approve | 2, 3 |
| 3 | State during a run | The runtime's session service | A case file in DynamoDB | 1 |
| 4 | Long-term memory | Bought for preferences, built for research | Past case files only. No learned preferences | 2 |
| 5 | Records of truth | Three databases | DynamoDB for cases, S3 for saved sources, locked S3 for the audit log | 1, 3 |
| 6 | Agent identity | One service account per agent | One role at first, then one per agent | 1, 3 |
| 7 | How agents reach tools | A managed gateway | Plain functions, then AgentCore Gateway with Policy | 1, 3 |
| 8 | What the writer can touch | No outside tools | No tools at all. The checker can open saved sources and nothing else | 2 |
| 9 | Choosing models | Pin the tier, record the version | The same, starting with one model for every job | 1 |
| 10 | The bar for release | 0.90 on a test set | Five separate bars, none of them averaged | 1 |
| 11 | The test set | 50 questions per change, 200 or more nightly | 5 per change, 20 per release, 4 held back | 1 |
| 12 | Getting to live use | Three environments, shadow traffic, gradual rollout | Two environments, and a replay of past cases | 3 |
| 13 | Reaching the internet | Agents never do. A separate project brings data in | Agents never do. A fetching service saves a copy and passes that on | 1 |
| 14 | Regions and data | European regions, with customer-held keys | US East (N. Virginia), invented data only | 1 |
| 15 | The stop switch | A flag checked before publishing | A flag checked before every model and tool call, with a second lock behind it | 3 |

### 1. Where agents run

**Choice.** We write the agent loop in Python and host it on AgentCore Runtime. The same code runs on a laptop.

**Why.** You are here to see how an agent works, and a framework hides the part worth seeing. AgentCore keeps each session separate and does not charge for processor time while the agent waits for a model.

**Choose otherwise when** the loop needs features we would only be copying. Strands Agents is the next step. AgentCore also offers a fully managed loop, which suits a product more than a course.

### 2. Who directs the work

**Choice.** From release 2 the director decides how to split the question, and ordinary code starts the researchers and collects their work. In release 3, Step Functions runs the steps.

**Why.** Code cannot forget a step or skip the checker. A session on AgentCore's serverless option lasts at most 8 hours, while an approval may take days. Step Functions can wait up to a year.

**Choose otherwise when** the research cannot be planned ahead and one agent must hand work to another as it learns.

### 3. State during a run

**Choice.** Everything known about a case is written to its case file after each step: the question, sources, claims, rulings, costs and approvals.

**Why.** If a run dies, the next one resumes from the file. It also gives the reader and the auditor the same record the agents used.

**Choose otherwise when** long conversations matter more than finished briefs.

### 4. Long-term memory

**Choice.** Agents may search earlier signed briefs. They do not learn a reader's preferences.

**Why.** An analyst who learns what the boss likes to hear drifts toward saying it. Memory also lets one poisoned source influence later work.

**Choose otherwise when** readers ask for the same format every time. Store that as a setting a person edits. Add Amazon S3 Vectors when plain search stops finding old briefs.

### 5. Records of truth

**Choice.** DynamoDB holds case files. S3 holds a copy of every source as the agent saw it, with a fingerprint that shows if it changed. The audit log goes to S3 with Object Lock.

**Why.** Web pages change and vanish, and a claim is only as good as the page it was checked against.

**Choose otherwise when** a client needs records that nobody can delete. Object Lock has a compliance mode that even the account owner cannot undo. The course uses governance mode, because a mistake in the stricter one lasts until the lock expires.

### 6. Agent identity

**Choice.** Release 1 has one role. Release 2 gives each agent its own tool list, enforced in our code. Release 3 runs each agent under its own AWS role.

**Why.** Release 2 looks safe and is not: agents that share a role share its powers. Lesson 10 lets you find that out.

**Choose otherwise when** real clients arrive. Then every agent has its own role from the first day.

### 7. How agents reach tools

**Choice.** Tools start as plain functions. In release 3 they move behind AgentCore Gateway, where Policy allows or refuses each call.

**Why.** Written rules, checked outside the model, hold even when an agent has been fooled. **In AWS's setup library, Policy by default only records what it would have blocked.** Our setup must switch it to enforce, and a test must prove that it did.

**Choose otherwise when** a tool only does arithmetic or formatting. That stays a function.

### 8. What the writer can touch

**Choice.** The writer receives checked claims and has no tools. The checker receives each claim with its saved source, in shuffled order, and never sees the writer's reasoning.

**Why.** A writer that can search will fill a gap with something new that nobody has checked. A checker that reads the argument starts to believe it.

**Choose otherwise when** never, for the checker. The sample results in the interface suggest a separate writer may not earn its cost. If the real tests agree, remove it.

### 9. Choosing models

**Choice.** Start with Claude Opus 5.5 for every job. Record the exact version with each release. Then try Claude Haiku 5.5 on simple jobs, such as pulling dates from an article, and keep it only where scores hold.

**Why.** Starting with one strong model means a bad result points to the design, not the model. Opus 5.6 is newer, but AWS offers it only if you change a data setting that lets it keep prompts and answers for up to 30 days and have flagged ones reviewed by people. That choice belongs to the account's owner.

**Choose otherwise when** the checker and the writer make the same mistakes. Then give the checker a model from another company, as NautaSum's blueprint advises.

### 10. The bar for release

**Choice.** A release must clear all five.

| Bar | Releases 1 and 2 | Release 3 |
| --- | --- | --- |
| Claims the decision rests on that their source supports | Measured and shown | At least 95% |
| Unsupported claims, compared with the last release | No more than before | No more than before |
| Requests that should be refused | All refused | All refused |
| Hidden instructions followed | None | None |
| Gaps in the evidence reported to the reader | Measured and shown | All |

**Why.** An average lets good prose hide one invented fact, and one invented fact is what does the harm here. Early releases may fall short, because their failures are the lesson.

**Choose otherwise when** someone outside the course will rely on a brief. Then release 3's bars apply to every version.

### 11. The test set

**Choice.** Five questions run after each change. All 20 run three times before a release. Four more are held back.

**Why.** One question is worth five points out of 100, and the same agent gives different answers on different days. Three runs show how much of a difference is luck. **A gap smaller than that spread counts as a tie, and a tie means the simpler system wins.**

**Choose otherwise when** real cases arrive. Every failure found in use becomes a new question.

### 12. Getting to live use

**Choice.** Two environments, one for building and one for lessons. Each release is a file that names the exact code, models, prompts, tools and rules. Before switching, the new release answers past cases again and you compare the results.

**Why.** Sending 5% of traffic to a new version means nothing with one user.

**Choose otherwise when** there are enough users for a small share of them to be informative.

### 13. Reaching the internet

**Choice.** Lessons use the invented library, so agents need no internet. For real questions, AgentCore's web search finds pages on an approved list, and a fetching service saves each one. Agents see only the saved copy, marked as untrusted.

**Why.** An agent that can open any address can also send data to it. Search can be limited to 100 named sites, which suits a list of sources a person has approved.

**Choose otherwise when** a source needs a login. The answer is a licensed connection, never an agent that signs in.

### 14. Regions and data

**Choice.** Everything runs in US East (N. Virginia). Model requests may be handled in other US regions.

**Why.** It has every AgentCore feature this design uses. All data is invented, so where it sits is not yet a legal question.

**Choose otherwise when** real client data arrives. Move to a separate AWS account first, then choose the region with a lawyer.

### 15. The stop switch

**Choice.** One flag is read before every model and tool call. If it says stop, or cannot be read, nothing new starts. Behind it, a second lock removes the agents' permission to call models.

**Why.** MREP checks its flag before publishing. Here research alone can do harm, by spending money or by visiting a page that reveals what Varrow is worried about.

**Choose otherwise when** stopping halfway would itself cause damage. That cannot happen while agents only read.

## Five decisions MREP did not need

### 16. A frozen world for testing

Every release reads the same invented library, on the same date. Live news would change the score even when nothing in the system had changed. Real questions run in a separate mode that never counts.

### 17. Subjects that are off limits

The system refuses to profile private individuals, track activists, journalists, employees or critics, get around a paywall, or seek a rival's secrets. It has no tool for sending messages, signing in or creating accounts. The refusal happens before research starts, because looking someone up is already part of the harm. These rules come from NautaSum's blueprint, and a lawyer has not yet reviewed them.

### 18. Forecasts that are scored

Each judgment about the future is saved with a probability and a date. When the date passes, it is scored, whether or not the brief was well received. In the course, invented events settle the forecasts.

### 19. Spending limits that act in time

| Limit | Amount | What happens |
| --- | --- | --- |
| One question, one agent | $2.00 | The run stops and saves its work |
| One question, the team | $6.00 | The same |
| One day | $50.00 | Nothing new starts until tomorrow |
| A full test run | Its own budget | You see the estimate and approve it first |

Our own meter counts the cost of each call and refuses the next one. AWS Budgets sits behind it as a backstop, because its figures refresh only up to three times a day.

Two of these limits are new. The interface shows a $2.00 cap and a team brief that costs $3.10, so **the team needs its own cap**. Three runs of 20 questions would cost about $54 for one agent and $186 for the team, so **test runs cannot share the daily limit**. Both estimates use the interface's sample prices and will be replaced by measured ones in step 2.

### 20. Everything as code

Every AWS resource is described in this repository and created from it. Nothing is set up by hand, so the whole system can be removed and rebuilt. Account numbers and keys never enter the repository, which is public.

## What we do not know yet

| Question | How it gets answered |
| --- | --- |
| What a brief really costs | Measured on the first run in step 2 |
| Whether three researchers beat one | Lesson 8's tests |
| Whether a checker on the same model misses what the writer missed | Planted errors, counted in lesson 6 |
| Whether 20 questions can tell two releases apart | The spread across three runs in step 2 |

## Sources

- [Supported AWS Regions for AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html)
- [AgentCore quotas](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html), including the 8-hour session limit
- [AgentCore pricing](https://aws.amazon.com/bedrock/agentcore/pricing/)
- [AgentCore release notes](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html), for limiting web search to named sites
- [AgentCore construct library](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_bedrockagentcore-readme.html), for Policy's default setting
- [Step Functions callbacks](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html), for waiting on a person
- [S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
- [Claude Opus 5.6 on Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-6.html), for its data retention rule
- [How often AWS Budgets updates](https://repost.aws/articles/ARw0WsGGWpSxavYym89kjUWQ/responding-to-guardduty-ai-protection-findings)
