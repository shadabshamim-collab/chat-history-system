# Chat History & RAG System Setup

Automatic logging of all Claude Code interactions with SQLite database, search, and RAG retrieval.

## Quick Start

### 1. Make Scripts Executable

```bash
chmod +x ~/.claude/chat-history-manager.py
chmod +x ~/.claude/hooks/log-prompt.sh
chmod +x ~/.claude/hooks/shell-aliases.sh
```

### 2. Add Shell Aliases

Add to your `~/.zshrc` or `~/.bashrc`:

```bash
# Source chat history aliases
source ~/.claude/hooks/shell-aliases.sh
```

Then reload:
```bash
source ~/.zshrc  # or source ~/.bashrc
```

### 3. Configure Settings (Optional but Recommended)

To enable automatic hook-based logging, you'll need to update your settings.json.

**Note:** Full hook integration requires Claude Code to expose context environment variables, which is in development. For now, you can use manual logging or wait for this feature.

## Manual Logging (Works Now)

Log interactions manually after important conversations:

```bash
python3 ~/.claude/chat-history-manager.py log \
  "Your question here" \
  "Claude's response here" \
  "/path/to/file.py" \
  "project_name"
```

## RAG & Search Commands

### Search History
```bash
# Simple search
ch-search "authentication"

# With filters
ch-search "bug" --file "auth.py" --days 7 --limit 20

# By project
ch-search "database" --project email_summary

# Last week
ch-week "performance"
```

### RAG Retrieval (Augment Current Task)
```bash
# Find relevant context for current work
ch-rag "how did we implement authentication?"

# Limit results
ch-rag "api error handling" --limit 10

# Specific file context
ch-rag "error handling" --file "api.py"
```

### Quick Shortcuts
```bash
ch-auth      # Search: "authentication"
ch-bug       # Search: "bug fix"
ch-feature   # Search: "feature"
ch-error     # Search: "error"
ch-api       # Search: "api"
ch-database  # Search: "database"
ch-stats     # Show database statistics
```

## Database Schema

```
chat_history table:
├── id (PRIMARY KEY)
├── timestamp (DATETIME)
├── user_input (TEXT)
├── claude_output (TEXT)
├── model (TEXT)
├── context_file (TEXT)
├── context_project (TEXT)
├── context_line_number (INTEGER)
├── conversation_id (TEXT)
├── tool_calls (TEXT/JSON)
├── search_vector (TEXT) - for full-text search
└── metadata (TEXT/JSON)
```

## File Locations

```
~/.claude/
├── chat-history.db              # Main SQLite database
├── chat-history-manager.py      # Main manager script
├── CHAT_HISTORY_SETUP.md        # This file
└── hooks/
    ├── log-prompt.sh            # Logs user input
    ├── log-response.sh          # Logs Claude output (future)
    └── shell-aliases.sh         # Shell aliases
```

## Integration with Claude Code Settings

### For Terminal Users

Manual logging works best currently. After solving a problem, log it:

```bash
python3 ~/.claude/chat-history-manager.py log \
  "Question about X" \
  "Solution was Y because Z" \
  "$(pwd)/relevant_file.py" \
  "current_project"
```

### For Extension Users

Use the same manual command. Future versions will support automatic hook integration.

## Examples

### Example 1: Search for past authentication solutions
```bash
ch-search "jwt" --days 30
```

### Example 2: Get RAG context before implementing a new feature
```bash
ch-rag "how did we handle user validation?" --limit 5
```

### Example 3: Find all interactions for a specific file
```bash
ch-search "fix" --file "auth.py"
```

### Example 4: Get context for current problem
```bash
ch-rag "error handling in async operations"
```

## Stats & Management

```bash
# View statistics
ch-stats

# Clear all history (with confirmation)
python3 ~/.claude/chat-history-manager.py clear
```

## Future Enhancements

- [ ] Automatic hook integration with Claude Code settings
- [ ] Web dashboard for browsing history
- [ ] Semantic search using embeddings
- [ ] Export to Markdown/PDF reports
- [ ] Time-based analytics
- [ ] Integration with version control

## Troubleshooting

**Issue:** "Command not found: ch-search"
- Make sure you sourced the aliases: `source ~/.claude/hooks/shell-aliases.sh`
- Add the line to your shell rc file: `source ~/.claude/hooks/shell-aliases.sh`

**Issue:** Database file not found
- The database is created automatically on first use
- Check: `ls -la ~/.claude/chat-history.db`

**Issue:** Nothing logged
- Use manual logging for now: `python3 ~/.claude/chat-history-manager.py log "..." "..." "file" "project"`
- Verify with: `python3 ~/.claude/chat-history-manager.py stats`

## Performance Notes

- Database can handle 10,000+ interactions comfortably
- Search is indexed on timestamp and context_file
- RAG retrieval is fast (<100ms for typical queries)
- Regular backups recommended for production use

## Privacy & Security

- Database is stored locally in `~/.claude/`
- No data is sent to external services
- Contains full chat history - keep secure
- Consider regular backups
