#!/bin/bash
# Installs Desktop Kitten as a login item using a macOS LaunchAgent, so it
# starts automatically every time you log in - no need to open Terminal
# and run it by hand again.
#
# Safe to run more than once - it just replaces the previous install.
# To undo this later, run: bash uninstall_autostart.sh

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PYTHON_PATH="$(which python3)"
PLIST_LABEL="com.desktopkitten.autostart"
PLIST_PATH="$HOME/Library/LaunchAgents/${PLIST_LABEL}.plist"

if [ ! -f "$SCRIPT_DIR/desktop_pet.py" ]; then
    echo "Couldn't find desktop_pet.py in $SCRIPT_DIR"
    echo "Run this script from the same folder as desktop_pet.py."
    exit 1
fi

echo "Using Python at: $PYTHON_PATH"
echo "Cat script at:    $SCRIPT_DIR/desktop_pet.py"

mkdir -p "$HOME/Library/LaunchAgents"

cat > "$PLIST_PATH" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>${PLIST_LABEL}</string>
    <key>ProgramArguments</key>
    <array>
        <string>${PYTHON_PATH}</string>
        <string>${SCRIPT_DIR}/desktop_pet.py</string>
    </array>
    <key>WorkingDirectory</key>
    <string>${SCRIPT_DIR}</string>
    <key>RunAtLoad</key>
    <true/>
    <key>StandardOutPath</key>
    <string>/tmp/desktopkitten.log</string>
    <key>StandardErrorPath</key>
    <string>/tmp/desktopkitten.err</string>
</dict>
</plist>
EOF

# Reload if it was already running from a previous install
launchctl unload "$PLIST_PATH" 2>/dev/null || true
launchctl load "$PLIST_PATH"

echo ""
echo "Done! Kitty just started, and will start automatically every login from now on."
echo ""
echo "If something looks wrong, check these log files:"
echo "  /tmp/desktopkitten.log"
echo "  /tmp/desktopkitten.err"
echo ""
echo "To stop autostart later: bash uninstall_autostart.sh"
