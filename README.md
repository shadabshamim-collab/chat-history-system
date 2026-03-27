# Chat History & RAG System for Claude Code

Automatic logging of all Claude Code interactions with SQLite database, full-text search, and RAG (Retrieval-Augmented Generation) retrieval.

## Features

- 🔄 **Automatic Logging** - Capture all chat interactions (question + answer)
- 🔍 **Full-Text Search** - Search across all past conversations
- 🎯 **RAG Retrieval** - Augment current tasks with relevant past solutions
- ⚡ **Fast Queries** - SQLite database with indexing
- 🏷️ **Context Capture** - Store file paths, projects, timestamps
- 📊 **Statistics** - Track interactions across projects
- ⌨️ **Shell Aliases** - Quick shortcuts for common searches

## Quick Start

### 1. Install

```bash
# Copy to your ~/.claude directory
cp chat-history-manager.py ~/.claude/
cp -r hooks ~/.claude/
```

### 2. Load Aliases

Add to `~/.zshrc` or `~/.bashrc`:

```bash
source ~/.claude/hooks/shell-aliases.sh
```

### 3. Log Your First Interaction

```bash
python3 ~/.claude/chat-history-manager.py log \
  "Your question" \
  "Claude's answer" \
  "file_path" \
  "project_name"
```

## Usage

### Search History
```bash
ch-search "authentication"
ch-search "bug" --file "auth.py" --days 7
ch-week "performance"
```

### RAG Retrieval (Get Context for Current Task)
```bash
ch-rag "how did we implement auth?"
ch-rag "error handling" --limit 10
```

### Quick Shortcuts
```bash
ch-auth      # Find authentication solutions
ch-bug       # Find bug fixes
ch-error     # Find error handling
ch-api       # Find API patterns
ch-database  # Find database queries
ch-stats     # View statistics
```

## Database

SQLite database stored at `~/.claude/chat-history.db`

```
Stores:
├── user_input       - Your question
├── claude_output    - Claude's response
├── context_file     - File you were working on
├── context_project  - Project name
├── timestamp        - When it happened
└── metadata         - Additional info
```

## Documentation

- **Setup Guide:** See `CHAT_HISTORY_SETUP.md`
- **Quick Start:** See `CHAT_HISTORY_QUICKSTART.md`

## Commands

```bash
log <input> <output> [file] [project]    # Log interaction
search <query> [options]                  # Search history
rag <query> [options]                     # RAG retrieval
stats                                     # Show statistics
clear                                     # Clear all history
```

## Options

```
--file <pattern>     Filter by file name
--project <name>     Filter by project
--days <n>          Look back n days
--limit <n>         Max results to return
```

## Examples

### Manual Logging
```bash
python3 ~/.claude/chat-history-manager.py log \
  "How to implement JWT?" \
  "Use RS256 with httpOnly cookies" \
  "src/auth.py" \
  "email_summary"
```

### Search
```bash
ch-search "database migration" --days 7
ch-search "bug" --file "api.py" --limit 20
```

### RAG
```bash
ch-rag "async error handling"
ch-rag "database transactions" --limit 5
```

## Directory Structure

```
chat-history-system/
├── chat-history-manager.py      # Main manager script
├── README.md                      # This file
├── CHAT_HISTORY_SETUP.md         # Full documentation
├── CHAT_HISTORY_QUICKSTART.md    # Quick start guide
└── hooks/
    ├── log-prompt.sh            # Logging hook
    ├── log-response.sh          # Response logging hook
    └── shell-aliases.sh         # Shell aliases
```

## Setup in Claude Code Settings

For automatic hook integration (coming soon):

Update `settings.json` with:
```json
{
  "hooks": {
    "before_prompt_submit": "~/.claude/hooks/log-prompt.sh",
    "after_tool_result": "~/.claude/hooks/log-response.sh"
  }
}
```

## Workflow

1. **Solve a problem** → Get Claude's answer
2. **Log it** → `python3 ~/.claude/chat-history-manager.py log "Q" "A" "file" "project"`
3. **Next similar problem** → `ch-rag "similar topic"`
4. **Claude uses context** → Informed by your past solutions!

## Performance

- Handles 10,000+ interactions comfortably
- Indexed search (<100ms typical)
- RAG retrieval is fast and lightweight

## Privacy & Security

- Database stored locally in `~/.claude/`
- No external API calls
- Contains full chat history - keep secure
- Regular backups recommended

## License

MIT

## Contributing

Contributions welcome! Areas for enhancement:
- Web dashboard
- Semantic search with embeddings
- Export to Markdown/PDF
- Time-based analytics
- Integration with version control

---

**Ready to use?** Start with: `source ~/.zshrc` then try `ch-stats`
