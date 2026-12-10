Title: Putting Agents on Shifts
Date: 2026-12-11 03:00
Slug: agents-on-a-schedule
Category: Notes
Tags: AI, Workflow, Agent
Summary: Scheduled tasks drive agents through large pieces of work, and I try to keep up with them.

点击前往[中文版]({filename}agents-on-a-schedule-cn.md)。

I have been trying out a new workflow. My side projects and part of my research work are now driven by scheduled tasks, and agents move them forward on their own. Agents work at set times, write their results down as documents, and collect whatever they are unsure about in one fixed issue for me to decide. I go to work during the day and hold court when I get home in the evening; every so often we review and adjust the direction. After running it for a while, both the experience and the results have gone beyond what I expected.

## Don't sprint up the mountain

When I first started working with AI, my idea was simple: to get something done, pile on every related plugin and skill, apply my homebrew prompt engineering to craft one magnificent prompt, then wait for the AI to deliver, much like making a wish. As the models got stronger, I installed fewer plugins and skills, and my prompts got more and more casual.

Then the projects got more complex and the research went deeper, and getting results straight out of one conversation became very hard. So I wrote a skill called Keep Calm and YOLO On: brainstorm a complete plan with the agent first, then dispatch subagents to carry it out step by step, each step going through spec, implementation, review and acceptance. A very proper process.

Like every proper process, it did not work very well. After the brainstorm, the plan was written down as something like a constitution, but most problems only show up while the work is being done, the constitution could not be amended, and so execution kept drifting. The agent was stuck too: the goal set at the start was this, and I can't reach it, so now what? It started spinning on itself and inventing all sorts of strange things to have something to hand in.

On December 5, I [retired](https://github.com/nervouna/agent-workflows/pull/8) the skill.

Eventually I realized that people simply do not work that way. Human work has handovers and records, and it moves forward bit by bit. Nobody expects to sprint to the summit of Everest in a single day.

## Cadence should fit the project

My three main projects are the input method [InkFlow](https://github.com/nervouna/InkFlow), the personal assistant [Alfred](https://github.com/nervouna/alfred) and the password manager [Real Coffee](https://github.com/nervouna/real-coffee). All three are driven by scheduled tasks, at completely different cadences.

| Project | Fast cadence | Slow cadence |
|---|---|---|
| InkFlow | Research on Tuesday, iteration on the quality data on Wednesday, repository slimming on Thursday, release on Friday | The data review every Wednesday |
| Alfred | Autonomous development every four hours, operations check once a day | Review and planning every Sunday |
| Real Coffee | A run every hour, as long as the development lock is free | Not switched on yet |

InkFlow is the most stable project and has the longest history, so it gets one round a week, with each weekday given its own job, much like the weekly rhythm of a small team. I file my feedback as GitHub Issues, and the scheduled tasks fold it into that week's work.

Alfred is built on Anthropic's Claude Agent SDK. It has been running for a while and its upstream is fairly stable. Every four hours it looks for problems in my usage logs and records, works out solutions and moves development forward on its own, so it iterates quickly, with a structured review once a week.

Real Coffee is the most aggressive. It has just started, with a long list of problems to fix and features to build, so it runs every hour, around the clock.

I started Real Coffee because Bitwarden's client is painful to use. I replaced my 1Password subscription with Bitwarden and assumed I would get used to it. After almost a month, I still had not. It has no API key field, which I need every day, so I made do with secure notes. Its interface is designed for teams with several vaults side by side, and for a single user every item carries the line "No folder", as if I might not have noticed. So I decided to write a client from scratch, with Vaultwarden as the server.

The cadences differ because the known workload differs. Real Coffee has the most features to fill in, so it runs most often; InkFlow has little to do, so one round a week is enough. Whether a project needs a slow review cadence depends mostly on how clear its goal is. InkFlow and Alfred are in maintenance, and their goal is vague ("make it better to use"), so they need regular reviews. Real Coffee's review task already exists but is switched off: its goal today is a product that already exists. Once the features are mostly covered and I start using it every day, it will move to a steadier cadence as well.

## Goals and reviews

YOLO On and Real Coffee both had a spec that did not change. One failed and the other is doing great (so far). The key difference is where the spec came from.

YOLO On's spec was dreamed up in a brainstorm. It might not be achievable at all, and new problems turned up along the way. Real Coffee's spec is simple: a clearly defined subset of Bitwarden's features. I marked out the features I use, and anything I did not mention is either left out or postponed. The reference client only answers "how", and my list decides "what". Otherwise the agent would copy Bitwarden so faithfully that "No folder" would come along too.

Wherever the spec comes from, the fast cadence only executes. Changing the goal belongs to the review, and I have to be there. InkFlow's Tuesday research task, for example, states that only a human edits the list of research themes, and only a human closes a research issue.

## Holding court

When an agent is unsure about something, it carries on with its own best judgment and puts the question in one fixed issue, such as Alfred's [#256](https://github.com/nervouna/alfred/issues/256), where it waits for me to hold court each evening.

What I deal with comes in two kinds. One is a choice between several options the agent has drawn up from my requirements. The other is an action only a human can take: spending money, signing in to my own accounts, handling a device, or granting the agent a permission.

The agents' memorials to the throne all follow roughly the same format:

- "Default meanwhile": what the agent does until I reply. If I don't come home in the evening, the project keeps moving.
- Roughly how much of my time the item needs: "1 minute" or "2 minutes".
- How it will be checked: "Verified by" is followed by things that can be checked, such as logs, version numbers and events.

The hard parts, finding problems and working out solutions, are done during the day. What is left for me is making the decision, and that costs very little.

## When agents try too hard

Some things still slip through.

I once asked Alfred to watch an online store and tell me when an item was back in stock. My idea was to install a browser on a VPS, stay signed out, and have a scheduled task refresh the page. There was no browser at the time, so Opus decided the request could not be met and designed a tool of its own called Watcher: it polls a JSON document at a fixed address and notifies me when it changes. Because it parses structured data, no model reasoning is needed. When it reported back, it was rather proud of it (in a good way), and considered it an elegant design.

The trouble was that browsers arrived soon after: one on a cloud VPS, using Playwright, and one on my own computer, which Alfred connects to directly. Both worked quickly, and I never used Watcher once.

The issues record its whole life. On November 30, four issues opened together: the client contract, server-side polling, a confirmation card, and waking a task on a hit. On December 1, the app could show, pause and delete watchers. On December 4, [#473](https://github.com/nervouna/alfred/issues/473) fixed a bug where a test failed whenever a random id contained 42. On December 9, [#539](https://github.com/nervouna/alfred/issues/539) and #540 removed it in two steps, and the removal notes say that not a single watcher had ever been created on the instance.

I found it during a review. I asked Alfred how many tools it now had, and in the list was Watcher. I asked where this tool came from, and it said it was my requirement. I said I had never asked for it. After checking the records, it admitted that the requirement was mine, the solution was its own invention, and it had not asked me first.

Since then we have an agreement: any requirement or technical solution that I did not explicitly put forward myself gets its own entry in the owner decision issue, so that at least I know about it.

The same initiative turned out well in Real Coffee. SSH keys were not on my list at first. The agent thought of them and asked me whether to add them. I agreed, and only then did they go into development.

This has happened more than once. Alfred's decision record contains a correction: a rule that "only counts go into the repository" had been set by an agent, and was later taken to be mine.

## When agents give up

Watcher is one kind of failure: when a goal is out of reach, the agent builds something of its own to fill the gap. In research I ran into the opposite failure: when it lacked information that only the physical world could provide, or that only I knew, the agent gave up on its own.

I use the same rule for both: carry on based on your best guess, and at the same time ask me, listing what I need to confirm or provide. That way the loop never stops. The "Default meanwhile" above means the same thing.

Another useful setting is permission to hand in a blank page. In InkFlow's research task I state plainly: if nothing is worth borrowing in a given week, say so, and don't pad the report.

It also remembers the directions that failed. A language-model reranker and the octagram grammar model were both measured as net negative on my real input records, so ideas of that family are not raised again.

When ten or more research issues are open, it stops opening new ones, so that it does not produce faster than I can digest.

## Semi-automatic research

Much of my research work at the company now follows the same pattern. I can't share specific examples, but the method is the same: each topic I care about is a scheduled task, at its own cadence. Some run once every workday, others less often, and every result (or blank page) has to land in a Feishu document.

Every research task also has a goal: prove a proposition, challenge an assumption, or establish a fact. Until the goal is met, the research continues. Depending on the topic, the agent and I do an in-depth review every week, every two weeks or every month: we go through everything known so far, look at how far we still are from the goal, and see what new findings and inferences have turned up. Looking back, every review has been a large thought experiment, and a thoroughly satisfying one.

InkFlow's Tuesday research is an example I can share. It reads the updates of upstream projects such as librime and rime-ice, then takes a rotating theme from another field, such as ranking, speech decoding or personalization, and evaluates promising ideas for InkFlow: which measured weakness it addresses, where in the pipeline it would run, what it costs, and how replay would accept it.

By the way, this task used to include language-model research as well, such as distilling a 0.6B model from a larger one so that it picks up some ranking tricks and improves first-character and two-character candidates in long contexts. That part has been taken out of the task. The reason is simple: in Claude, the task was flagged as frontier model research. Thanks, Dario.

## Who knows more, me or my documents?

Since adopting this workflow, I feel my knowledge and skills have been growing faster than at any time before, though that may just be me feeling good about myself for now.

One thing I am sure of: the one who knows more has to be me. Reporting and assigning work are outlets that in the end I have to handle myself. If I don't really understand, and only read out what the agents wrote for me, first, it won't hold up to questioning, and worse, without knowledge I have made my own, I can't keep working at the same level over time. So whatever the truth is, I will keep trying to keep up with the models, at least while I still can.
