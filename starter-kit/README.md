# Starter kit

Run a self-improvement loop on your own computer in a minute, change one rule, and send us your first pull request.

You need Python 3.9 or newer. There is nothing to install, and no AI model, key or cost is involved.

## 1. Run it

```bash
git clone https://github.com/opensingularityalliance/community.git
cd community/starter-kit
python3 loop.py
```

On Windows, type `py` instead of `python3`. You'll see something like this:

```text
Practice: 200 loop runs per rule, 2000 task runs each. Numbers are percentage points.

rule                   true gain      8 of 10 runs   own score too high by   harmful changes kept
first_impression            -8.0    -26.9 to +15.6                    +8.7                    7.3
patient                     +4.7     +0.0 to +15.6                    +2.8                    0.1
```

## 2. What you're looking at

An agent solves about 30% of its tasks. A loop proposes changes to it. Most do nothing, a few help, some harm. The loop only sees
which tasks pass and fail, and a **rule** decides whether a change stays. After 2,000 task runs the budget is used up.

- **True gain:** how much better the agent really got. A real experiment never sees this number. We do, because we built the simulation.
- **8 of 10 runs:** the same rule, repeated 200 times. Look how far apart the results are. This is why one run proves little.
- **Own score too high by:** how much the loop overrates its own agent.
- **Harmful changes kept:** changes that made the agent worse and stayed anyway.

This is a simulation with our own assumptions, not a measurement of real agents. It shows how luck enters a loop.

## 3. Write your own rule

Copy `rules/patient.py` to `rules/<your-github-name>.py` and change the function. It gets the results so far, one pair per task:
did the old agent pass, did the new one pass. It answers `True` (keep), `False` (drop) or `None` (test one more task).

```bash
python3 loop.py <your-github-name>
```

Try as often as you like. When you're done, run the final test **once**:

```bash
python3 loop.py <your-github-name> --final
```

If you change your rule after seeing the final test, it isn't a final test any more. If that happens, just say so.

## 4. Send it in

1. On GitHub, press **Fork** at the top of [this repository](https://github.com/opensingularityalliance/community).
2. Add your file to your copy. In the text at the top of the file, write your idea in one or two sentences, and paste the line from the final test.
3. Save it with a sign-off, `git commit -s`. It says that you're allowed to share this work. If you add the file on the GitHub website instead, end the
   commit message with the line `Signed-off-by: Your Name <your email>`. This line is public. GitHub offers a
   [private email address](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/setting-your-commit-email-address) for this.
4. Open a **pull request**. A person runs your rule, reads it and answers. We are volunteers, so this can take a few days.

We check that your rule runs and that we understand the idea. It doesn't have to beat the others. A rule that surprised you by failing is just as welcome.
Once it's merged, your name stands on it and you're invited as a member.

Stuck? Ask in [our Discord](https://discord.gg/CzqDfmpT9c) or in the issue. Say what you typed and what you saw.

## 5. Choose what comes next

| Level | What it means | Find a task |
|---|---|---|
| Beginner | One to two hours. You can use a terminal or read carefully. | [Beginner tasks](https://github.com/opensingularityalliance/community/issues?q=is%3Aopen+label%3A%22level%3A+beginner%22) |
| Intermediate | Half a day to two days. You write some code or compare sources. | [Intermediate tasks](https://github.com/opensingularityalliance/community/issues?q=is%3Aopen+label%3A%22level%3A+intermediate%22) |
| Expert | Several days, often in a small team. You plan and run an experiment. | [Expert tasks](https://github.com/opensingularityalliance/community/issues?q=is%3Aopen+label%3A%22level%3A+expert%22) |

The levels describe tasks, not people. Start wherever you like.

This kit is for learning. It isn't the starter kit with a safe boundary for real agents from our milestones. That one is still to be built.

Code in this folder: Apache 2.0. Text: CC BY 4.0.
