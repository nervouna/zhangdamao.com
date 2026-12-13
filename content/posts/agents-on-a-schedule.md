Title: Putting Agents on Shifts
Date: 2026-12-11 03:00
Slug: agents-on-a-schedule
Category: Notes
Tags: AI, Workflow, Agent
Summary: My agents work on a schedule. I try to keep up.

点击前往[中文版]({filename}agents-on-a-schedule-cn.md)。

I've been trying out a new workflow. I put my agents on a schedule and let them get on with my side projects and some of my research. They document their findings and collect questions for me in a single dedicated issue per project. I go to work during the day and hold court when I get home in the evening. Every so often we sit down to review how things are going and adjust course. I've enjoyed it more and gotten better results than I expected.

## Don't sprint up the mountain

When I first started working with AI, my idea was simple: to get something done, pile on every related plugin and skill, apply my homebrew prompt engineering to craft one magnificent prompt, then wait for the AI to deliver, much like making a wish. As the models got stronger, I installed fewer plugins and skills, and my prompts got more and more casual.

As my projects got more complex and I dug deeper into my research, it got harder to get anywhere in a single conversation. So I wrote a skill called Keep Calm and YOLO On. I'd brainstorm a complete plan with the agent, then send subagents off to carry it out step by step. At each step they'd read the spec, do the work, review it and check it against the acceptance criteria. A very proper process.

Like every proper process, it did not work very well. Once we finished brainstorming, the plan became a sort of constitution. Most problems only surfaced as we did the work, and we couldn't amend the constitution, so the work kept drifting further off course. The agent was stuck too. "You told me to do this, and I can't. Now what?" It started spinning its wheels and coming up with all sorts of bizarre ideas just to have something to show for its work.

On December 5, I [retired](https://github.com/nervouna/agent-workflows/pull/8) the skill.

Eventually I realized that people simply don't work that way. We document our work, hand it off to others and make progress a little at a time. Nobody expects to sprint to the summit of Everest in a single day.

## A different schedule for each project

My three main projects are the input method [InkFlow](https://github.com/nervouna/InkFlow), the personal assistant [Alfred](https://github.com/nervouna/alfred) and the password manager [Real Coffee](https://github.com/nervouna/real-coffee). I use scheduled tasks for all three, but the schedules look quite different.

| Project | Routine work | Reviews |
|---|---|---|
| InkFlow | Research on Tuesday, improvements based on quality metrics on Wednesday, repo cleanup on Thursday, release on Friday | Review quality metrics every Wednesday |
| Alfred | Autonomous development every four hours, operations check once a day | Review and planning every Sunday |
| Real Coffee | A run every hour, as long as the development lock is free | Not switched on yet |

From December 8 through 10, I counted 87 unattended development runs in the logs, [18 for Alfred](https://github.com/nervouna/alfred/issues/255) and [69 for Real Coffee](https://github.com/nervouna/real-coffee/issues/170). I pay for subscriptions, so I don't have a dollar figure for those runs.

InkFlow is the most stable of the three and has the longest commit history. One cycle a week is enough. Each day has its own job, much as it would on a small team. I file GitHub issues with my feedback, and the scheduled tasks fold it into that week's work.

I built Alfred on Anthropic's Claude Agent SDK. Alfred has been running for a while now, and the SDK is fairly stable. Every four hours, Alfred goes through my usage logs and records, spots problems, figures out how to fix them and gets to work. Changes come fast, so we take stock once a week.

Real Coffee runs on the most aggressive schedule. It's brand new, with a long list of bugs to fix and features to build, so it runs every hour, around the clock.

I started Real Coffee because Bitwarden's client is painful to use. I replaced my 1Password subscription with Bitwarden and assumed I would get used to it. After almost a month, I still had not. It has no API key field, which I need every day, so I made do with secure notes. The interface is designed for teams juggling several vaults. I use it on my own, and every single item has "No folder" underneath it, as if I might not have noticed. So I decided to write a client from scratch, with Vaultwarden as the server.

I set the schedule based on how much work I already know needs doing. Real Coffee has the longest backlog of features to build, so it runs most often. InkFlow has so little left to do that once a week is plenty.

Whether we need regular reviews depends mostly on how clear the goal is. InkFlow and Alfred are both in maintenance mode, and "make it nicer to use" is vague enough that we need to check in regularly. I've set up a review task for Real Coffee but left it switched off. For now, I know exactly what I want it to do. I can just point to Bitwarden. Once we've covered most of the features I need and I'm using it every day, I'll settle into a steadier rhythm there too.

## Goals and reviews

YOLO On and Real Coffee both had a spec that did not change. One failed and the other is doing great (so far). The key difference is where the spec came from.

YOLO On's spec was dreamed up in a brainstorm. It might not be achievable at all, and new problems turned up along the way. Real Coffee's spec is simple: a clearly defined subset of Bitwarden's features. I marked out the features I use, and anything I did not mention is either left out or postponed. The reference client only answers "how", and my list decides "what". Otherwise the agent would copy Bitwarden so faithfully that "No folder" would come along too.

Wherever the spec comes from, the agent's job on each routine run is to carry out the plan. Any change of direction has to wait for a review, and I need to be there for it. InkFlow's Tuesday research task, for example, explicitly reserves two things for humans. Only we can edit the list of research topics or close a research issue.

## Holding court

When an agent is unsure about something, it uses its best judgment and keeps going. It adds the question to the project's dedicated GitHub issue for me to look at when I get home.

I get two kinds of requests. Sometimes the agent has come up with several ways to do what I asked and wants me to pick one. Other times it needs me to do something only I can do, like spend money, sign in to one of my accounts, operate a device or give it access to something.

My agents usually tell me how much of my time each petition to the throne will take, often a minute or two. Here's [item 20 on Alfred's list](https://github.com/nervouna/alfred/issues/256), condensed.

> **Can I reclassify five problems you reported?**
>
> I left out the category when I logged them, so all five ended up under `other`. All five belong under `gap`, the category for things that are missing or broken.
>
> **Your call.** A one-word reply will do.
>
> **Default meanwhile.** Leave them under `other`. Nothing's waiting on this.
>
> **Verified by** the category counts after the change.

I told it to relabel them. The count for `gap` went from five to ten, `other` went from five to zero, and the total stayed at seventeen. Alfred had already [made the category a required field](https://github.com/nervouna/alfred/pull/470).

By the time I get home, the agents have usually done the hard part of spotting problems and working out solutions. If I don't make it home that evening, the work still goes on.

## When agents try too hard

Some things still slip through.

I once asked Alfred to watch an online store and tell me when an item was back in stock. My idea was to install a browser on a VPS, stay signed out, and have a scheduled task refresh the page. There was no browser at the time, so Opus decided the request could not be met and designed a tool of its own called Watcher. It polls a JSON document at a fixed address and notifies me when it changes. Because it parses structured data, no model reasoning is needed. When Opus told me about Watcher, it sounded quite pleased with itself. And honestly, it was a clever design.

I soon had two browsers up and running, one on a VPS via Playwright and one on my own computer that Alfred could connect to directly.

During a review I asked Alfred how many tools it had. There was Watcher on the list. I asked where it came from. Alfred said I'd asked for it. I said I hadn't. It went back through the logs and admitted that I'd asked for a restock alert. Watcher was its idea, and it had never run it by me.

Work on Watcher started on November 30. On December 4, Alfred even [fixed a test](https://github.com/nervouna/alfred/issues/473) that failed whenever a random ID contained 42. On December 9, we [removed it from the apps](https://github.com/nervouna/alfred/issues/539) and [the server](https://github.com/nervouna/alfred/issues/540). Nobody had ever created a single watcher on my instance.

I went back and added up the [token counts in the development log](https://github.com/nervouna/alfred/issues/255#issuecomment-7273607659). The five PRs that built Watcher took just over a million tokens, counting only the agents that wrote the code.

The restock check runs every day now. It uses a browser.

Watcher wasn't the only time an agent's idea got mistaken for mine. There's a correction in Alfred's decision log about the rule that "only counts go into the repository." It turns out an agent came up with that one too.

Since then, we've agreed that any requirement or technical solution I didn't explicitly propose gets its own entry in the owner decision issue. That way I at least know about it.

That same initiative paid off in Real Coffee. SSH keys weren't on my original list. The agent thought of them and asked if I wanted to add them. I said yes, and only then did it start working on SSH key support.

On December 10, while I was at work, six PRs landed in Real Coffee to support [SSH keys on macOS](https://github.com/nervouna/real-coffee/issues/241). At 2:03 pm the agent working on the last one pushed its code. Its session ended before it could open a PR.

The [2:44 pm run](https://github.com/nervouna/real-coffee/issues/170#issuecomment-7577818431) found the branch and opened the PR. The [3:44 pm run](https://github.com/nervouna/real-coffee/issues/170#issuecomment-7579218122) reviewed the code, ran the tests and merged it.

That evening I [tried it on my Mac](https://github.com/nervouna/real-coffee/issues/24#issuecomment-7590891221). It worked. The private key field grew ridiculously tall when I clicked Generate, though, and there was no SSH Keys section in the sidebar. [Both were fixed by the following evening](https://github.com/nervouna/real-coffee/issues/24#issuecomment-7620660935).

## When agents give up

Watcher is one way things can go wrong. When the agent can't do what I asked, it builds something else to fill the gap. In research I've seen the opposite happen. Sometimes the agent needs an observation from the physical world or a piece of information only I have. It just gives up.

I use the same rule for both cases. Go ahead with your best guess, but ask me at the same time. List exactly what you need me to confirm or supply. That keeps the work moving. It's the idea behind "Default meanwhile" above.

I also make it explicit that "I found nothing interesting this week" is a perfectly good research report. If the InkFlow agent finds nothing worth borrowing, I want it to say so and skip the padding.

The same goes for code. In [one weekly review](https://github.com/nervouna/InkFlow/issues/327#issuecomment-7537383686), the agent looked at 34,641 candidate selections from four weeks of my typing history. InkFlow still fell short of its target for getting two-character phrases right on the first try. None of the proposed fixes had enough evidence behind it, so the agent merged nothing.

The agent also remembers what didn't work. When we tested a language model reranker and the octagram grammar model on my actual typing history, both made things worse. The agent knows better than to suggest similar ideas again.

Once there are ten or more open research issues, the agent stops filing new ones so it doesn't generate ideas faster than I can evaluate them.

## Semi-automatic research

I do much of my research at work this way now. I can't share specific examples, but I set up a scheduled task for each topic I'm interested in. Some run every workday, others less often. The agent writes up each run in a Feishu document, even if there's nothing to report.

Each task has a goal, whether it's to prove a proposition, challenge an assumption or establish a fact. The research continues until we get there. Depending on the topic, the agent and I sit down for an in-depth review every week, every two weeks or once a month. We go over everything we know, figure out what's still missing and see what we've learned since the last review and what we can infer from it. Looking back, each review was an elaborate thought experiment. I had a blast.

One example I can share is InkFlow's Tuesday research. The agent checks what's changed in upstream projects like librime and rime-ice. Then it explores a topic from another field, rotating through areas like ranking, speech decoding and personalization. For each promising idea, we ask a few questions. Which weakness have we measured in InkFlow that this would address? Where in the pipeline would it run? What would it cost? How would we use replay tests to tell whether it actually worked?

By the way, this task used to include language-model research as well, such as distilling a 0.6B model from a larger one so that it picks up some ranking tricks and improves first-character and two-character candidates in long contexts. That part has been taken out of the task. The reason is simple: in Claude, the task was flagged as frontier model research. Thanks, Dario.

## Who knows more, me or my documents?

Since I started working this way, I feel like I've been learning faster than ever. Maybe I'm just feeling good about myself right now.

One thing I'm sure of is that I need to know more than my documents do. I'm still the one who has to explain what we've learned and decide who does what next. If all I can do is read aloud what my agents wrote, I'll be in trouble the moment someone asks a follow-up question. Worse, unless I've actually internalized what I've learned, I won't be able to sustain that level of work.

So I'll keep trying to keep up with the models. At least while I still can.
