#!/bin/bash
# Hook: Logs user input before submission
# Called by settings.json before_prompt_submit hook

CHAT_HISTORY_MANAGER="$HOME/.claude/chat-history-manager.py"

# Extract context from environment variables set by Claude Code
# These are set in settings.json
USER_PROMPT="$CLAUDE_USER_INPUT"
CONTEXT_FILE="$CLAUDE_CONTEXT_FILE"
CONTEXT_PROJECT="$CLAUDE_CONTEXT_PROJECT"
CONTEXT_LINE="$CLAUDE_CONTEXT_LINE"
CONVERSATION_ID="${RANDOM}-$(date +%s)"

# Log the interaction (output will be added later by log-response.sh)
python3 "$CHAT_HISTORY_MANAGER" log \
  "$USER_PROMPT" \
  "" \
  "$CONTEXT_FILE" \
  "$CONTEXT_PROJECT" \
  2>/dev/null

exit 0
