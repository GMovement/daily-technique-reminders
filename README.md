# Daily BJJ & Kickboxing Technique Reminders

Two small Python scripts that each pick a random technique every morning — Brazilian Jiu-Jitsu or kickboxing — and send it to you in Slack. A simple way to keep your training top of mind and add a little inspiration to your day.

## What's included

- `bjj_daily.py` — Selects a random BJJ technique (from a curated list of 50) and posts it to Slack via an Incoming Webhook.
- `kickboxing_daily.py` — Selects a random kickboxing technique (also from a curated list of 50) and posts it to Slack the same way.

## Prerequisites

- Python 3.8+ installed
- A Slack workspace where you can add an app
- The `requests` Python package

## Setup

### 1. Install the Python dependency

Open a terminal and run:

```powershell
pip install requests
```

### 2. Create a Slack Incoming Webhook

Follow these steps to create a webhook URL that lets the script post messages to Slack:

1. **Go to the Slack API apps page**  
   Visit [https://api.slack.com/apps](https://api.slack.com/apps) and sign in to your Slack workspace.

2. **Create a new app**  
   - Click **Create New App**.
   - Choose **From scratch**.
   - Give it a name like `Daily Technique Reminder`.
   - Select the workspace where you want to receive the messages, then click **Create App**.

3. **Enable Incoming Webhooks**  
   - In the app's settings sidebar, click **Incoming Webhooks**.
   - Toggle **Activate Incoming Webhooks** to **On**.

4. **Add a webhook to your workspace**  
   - Scroll down and click **Add New Webhook to Workspace**.
   - Choose the channel (or DM conversation) where you'd like to receive the daily technique.
   - Click **Allow**.

5. **Copy the Webhook URL**  
   - You'll see a new webhook URL that looks like:
     ```
     https://hooks.slack.com/services/T00000000/B00000000/XXXXXXXXXXXXXXXXXXXXXXXX
     ```
   - Copy this URL and keep it handy for the next step.

> **Tip:** Treat your webhook URL like a password. Anyone with this URL can post messages to that Slack channel, so avoid sharing it or committing it to a public repository.

### 3. Save the webhook URL as an environment variable

On Windows (PowerShell), run:

```powershell
setx SLACK_WEBHOOK_URL "https://hooks.slack.com/services/XXX/YYY/ZZZ"
```

Replace the URL with the one you copied from Slack.

After running `setx`, close and reopen your terminal (or restart any scheduled task session) so the new environment variable is available.

### 4. Test the scripts

Run each script manually to make sure everything is working:

```powershell
python C:\Users\YourName\bjj_reminder\bjj_daily.py
python C:\Users\YourName\bjj_reminder\kickboxing_daily.py
```

You should see a confirmation in the terminal for each one and messages in your Slack channel, for example:

```
🥋 Daily BJJ Technique #12: Bow and Arrow Choke
🥊 Daily Kickboxing Technique #7: Lead Teep (Front Kick)
```

If you see the messages in Slack, you're all set!

## Schedule it to run every morning at 6:00 AM (Windows)

You can use Windows Task Scheduler to run the scripts automatically each day. The steps below schedule `bjj_daily.py`; repeat them with `kickboxing_daily.py` (and a different task name) if you want both reminders.

### Option A: Task Scheduler (GUI)

1. Open **Task Scheduler**.
2. Click **Create Task** (not "Create Basic Task").
3. **General** tab:
   - Name: `Daily BJJ Technique`
   - (Optional) Select **Run whether user is logged on or not** if you want it to run in the background.
4. **Triggers** tab:
   - Click **New...**
   - Begin the task: **On a schedule**
   - Settings: **Daily**
   - Start: **6:00:00 AM**
   - Click **OK**.
5. **Actions** tab:
   - Click **New...**
   - Action: **Start a program**
   - **Program/script:** the full path to your Python executable (for example, `C:\Users\YourName\AppData\Local\Programs\Python\Python312\python.exe`)
     - To find it, run: `where python`
   - **Add arguments:** `C:\Users\YourName\bjj_reminder\bjj_daily.py`
   - **Start in:** `C:\Users\YourName\bjj_reminder`
   - Click **OK**.
6. Click **OK** to save the task.

### Option B: Command line (PowerShell)

```powershell
schtasks /Create /SC DAILY /TN "DailyBJJTechnique" /TR "\"C:\Path\To\python.exe\" \"C:\Users\YourName\bjj_reminder\bjj_daily.py\"" /ST 06:00
```

Replace `C:\Path\To\python.exe` with the full path to your Python executable.

## Make it your own (add more techniques!)

The technique lists live in `bjj_daily.py` (`BJJ_TECHNIQUES`) and `kickboxing_daily.py` (`KICKBOXING_TECHNIQUES`). Feel free to customize either one to match your game and your goals:

- **Add new techniques:** Add a new entry with the next number (e.g., `51: "Your Favorite Technique"`).
- **Update the random range:** If you add or remove techniques, update the range in `get_random_technique()` so it matches your list. For example, if you grow the list to 60 techniques, change `random.randint(1, 50)` to `random.randint(1, 60)`.
- **Personalize the list:** Swap in techniques you're currently drilling, add positional variations, or include your coach's favorite moves.

A great next step is to expand the list with techniques you want to focus on this month—it's an easy way to turn this reminder into a personalized training companion.

## Troubleshooting

- **`KeyError: 'SLACK_WEBHOOK_URL'`**  
  The environment variable isn't set in the current session. Re-run the `setx` command and open a new terminal.

- **No message appears in Slack**  
  Double-check that the webhook URL is correct and that the app was added to the intended channel.

- **Task Scheduler runs but nothing happens**  
  Make sure the task uses the full path to `python.exe`, and that the "Start in" directory is set to `C:\Users\YourName\bjj_reminder`. Also confirm the `SLACK_WEBHOOK_URL` environment variable is available to the user/account running the task.

---

Enjoy the daily reps of inspiration—oss! 🥋🥊
