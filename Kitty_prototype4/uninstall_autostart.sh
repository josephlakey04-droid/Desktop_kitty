#!/bin/bash
# Removes the autostart LaunchAgent installed by install_autostart.sh.
# Any already-running cat keeps running - this only stops it from
# launching automatically at future logins.

PLIST_PATH="$HOME/Library/LaunchAgents/com.desktopkitten.autostart.plist"

if [ ! -f "$PLIST_PATH" ]; then
    echo "Autostart isn't installed - nothing to do."
    exit 0
fi

launchctl unload "$PLIST_PATH" 2>/dev/null || true
rm -f "$PLIST_PATH"
echo "Autostart removed. Kitty won't launch automatically at login anymore."
