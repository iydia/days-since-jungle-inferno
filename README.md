# Days Since Jungle Inferno

So what's this app about?

> *It has been `N` days since the `Jungle Inferno Update` for `Team Fortress 2` was released on `October 20, 2017`*.

So I heard you want to set the above as your Discord activity status.

## How to run this manually

Clone this repo into some folder.
```bash
git clone https://github.com/iydia/days-since-jungle-inferno.git
```

Install the Discord RPC library and other dependencies.
```bash
python3 -m pip install pypresence python-dotenv
```

Copy `.env.example` into `.env`.
You will need to ask Lydia for the Discord application ID.

Open Discord.

Run this app.
```bash
python3 main.py
```
^ Every time you want the status, rerun this command.
Keep it running and it will update at midnight.

## Better Option: Automate Script on Computer Startup

Set some variables that will be referenced later.
```bash
cd ~
PYTHON_PATH="$(which python3)"
PROJECT_DIR="$(pwd)"
PLIST_PATH="$HOME/Library/LaunchAgents/com.jungleinferno.presence.plist"
```

Create the LaunchAgent.
```bash
mkdir -p "$HOME/Library/LaunchAgents"
```

Copy the contents of `setup.xml` into the LaunchAgent configuration file:
```bash
cp path/to/setup.xml "$PLIST_PATH"
```

Substitute variables.
```bash
/usr/libexec/PlistBuddy -c "Set :ProgramArguments:0 $PYTHON_PATH" "$PLIST_PATH"
/usr/libexec/PlistBuddy -c "Set :WorkingDirectory $PROJECT_DIR" "$PLIST_PATH"
```

Validate the Configuration.
```bash
plutil -lint "$PLIST_PATH"
```
Expected output: `OK`.

Register the LaunchAgent.
```bash
launchctl bootstrap gui/$(id -u) "$PLIST_PATH"
```
**The application will now start automatically upon login**.

Verify the Application.
```bash
launchctl list | grep jungleinferno
```
A numeric value in the first column indicates a running process

## Some Helpful Commands

Restart:

```bash
launchctl kickstart -k gui/$(id -u)/com.jungleinferno.presence
```

Inspect:

```bash
launchctl print gui/$(id -u)/com.jungleinferno.presence
```

Unload:

```bash
launchctl bootout gui/$(id -u)/com.jungleinferno.presence
```

Permanently remove automatic startup after unloading:

```bash
rm "$PLIST_PATH"
```
