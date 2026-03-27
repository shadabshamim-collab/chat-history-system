#!/bin/bash
# Claude Code Chat History - Shell Aliases
# Add to your ~/.zshrc or ~/.bashrc

CHAT_HISTORY_MGR="$HOME/.claude/chat-history-manager.py"

# RAG retrieval with shortcuts
alias ch-rag='python3 '$CHAT_HISTORY_MGR' rag'
alias ch-search='python3 '$CHAT_HISTORY_MGR' search'
alias ch-stats='python3 '$CHAT_HISTORY_MGR' stats'

# Quick shortcuts for common queries
alias ch-auth='python3 '$CHAT_HISTORY_MGR' rag "authentication" --limit 5'
alias ch-bug='python3 '$CHAT_HISTORY_MGR' rag "bug fix" --limit 5'
alias ch-feature='python3 '$CHAT_HISTORY_MGR' rag "feature" --limit 5'
alias ch-error='python3 '$CHAT_HISTORY_MGR' rag "error" --limit 5'
alias ch-api='python3 '$CHAT_HISTORY_MGR' rag "api" --limit 5'
alias ch-database='python3 '$CHAT_HISTORY_MGR' rag "database" --limit 5'

# Project-specific search
alias ch-proj='python3 '$CHAT_HISTORY_MGR' search --project'

# Last N days
alias ch-week='python3 '$CHAT_HISTORY_MGR' search --days 7'
alias ch-month='python3 '$CHAT_HISTORY_MGR' search --days 30'

# File-specific search
alias ch-file='python3 '$CHAT_HISTORY_MGR' search --file'

echo "✓ Chat history aliases loaded"
echo "  Use: ch-rag <query>, ch-search <query>, ch-stats"
echo "  Quick: ch-auth, ch-bug, ch-feature, ch-error, ch-api, ch-database"
echo "  Type 'python3 ~/.claude/chat-history-manager.py shortcuts' for more"
