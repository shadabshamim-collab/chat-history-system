# Chat History System - Quick Start Guide

## ✅ System Ready

Your chat history logging system is set up and ready to use!

**Database:** `~/.claude/chat-history.db`
**Manager:** `~/.claude/chat-history-manager.py`
**Documentation:** `~/.claude/CHAT_HISTORY_SETUP.md`

---

## 🚀 Get Started in 2 Minutes

### Step 1: Load Aliases
Add to your `~/.zshrc` or `~/.bashrc`:

```bash
source ~/.claude/hooks/shell-aliases.sh
```

Then reload your shell:
```bash
source ~/.zshrc
```

### Step 2: Log Your First Interaction

```bash
python3 ~/.claude/chat-history-manager.py log \
  "How do I implement user authentication?" \
  "Use JWT tokens with Bearer scheme for stateless auth" \
  "src/auth.py" \
  "email_summary"
```

### Step 3: Search & Retrieve

```bash
# Search for past solutions
ch-search "authentication"

# Get RAG context for current task
ch-rag "how did we implement auth?"

# View statistics
ch-stats
```

---

## 📋 Common Commands

| Command | Purpose |
|---------|---------|
| `ch-search "query"` | Search chat history |
| `ch-rag "query"` | RAG retrieval (augment current task) |
| `ch-stats` | Show database statistics |
| `ch-auth` | Quick search: authentication |
| `ch-bug` | Quick search: bug fixes |
| `ch-api` | Quick search: API patterns |
| `ch-week` | Search last 7 days |
| `ch-month` | Search last 30 days |

---

## 🎯 RAG Shortcuts

Pre-built shortcuts for common topics:

```bash
ch-auth      # Authentication solutions
ch-bug       # Bug fixes
ch-feature   # Feature implementations
ch-error     # Error handling
ch-api       # API patterns
ch-database  # Database queries
```

---

## 🔍 Advanced Search Examples

### By File
```bash
ch-search "bug" --file "auth.py" --limit 10
```

### By Project
```bash
ch-search "database" --project email_summary
```

### By Time Range
```bash
ch-week "performance"     # Last 7 days
ch-month "refactor"       # Last 30 days
ch-search "fix" --days 3  # Last 3 days
```

### RAG with Limits
```bash
ch-rag "API error handling" --limit 5
```

---

## 📊 Database Structure

```
Each logged interaction contains:
├── user_input       - Your question/request
├── claude_output    - Claude's response
├── context_file     - File you were working on
├── context_project  - Project name
├── timestamp        - When it happened
└── metadata         - Additional info
```

All searchable and retrievable for RAG!

---

## 🔄 Workflow

### Solving a Problem
1. Ask Claude a question
2. Get a solution
3. Log it: `python3 ~/.claude/chat-history-manager.py log "Q" "A" "file" "project"`

### Working on Similar Problem Later
1. Use RAG: `ch-rag "similar topic"`
2. Claude gets relevant past solutions
3. Augmented with historical context!

---

## 🛠️ Manual Logging Template

```bash
python3 ~/.claude/chat-history-manager.py log \
  "Your question" \
  "Claude's answer" \
  "file_path" \
  "project_name"
```

**Examples:**

```bash
# Log authentication solution
python3 ~/.claude/chat-history-manager.py log \
  "How to validate JWT tokens?" \
  "Decode token, verify signature, check expiry" \
  "src/middleware/auth.py" \
  "email_summary"

# Log bug fix
python3 ~/.claude/chat-history-manager.py log \
  "Why is the API returning 500 on login?" \
  "Missing environment variable for database URL" \
  "src/api/auth_routes.py" \
  "email_summary"

# Log feature implementation
python3 ~/.claude/chat-history-manager.py log \
  "How to implement email verification?" \
  "Send OTP via email, verify on click" \
  "src/services/email.py" \
  "email_summary"
```

---

## 📈 Statistics

View your chat history stats:

```bash
ch-stats
```

Output:
```
📊 Chat History Statistics:
  Total interactions: 42
  Unique files: 8
  Unique projects: 3
  First interaction: 2026-03-15 10:30:00
  Last interaction: 2026-03-27 14:45:00
```

---

## 🧹 Management

```bash
# Clear all history (with confirmation)
python3 ~/.claude/chat-history-manager.py clear
```

---

## 💡 Pro Tips

1. **Log immediately after solving** - While context is fresh
2. **Use specific file paths** - Helps filter later
3. **Include project name** - Search across projects
4. **Use RAG for similar problems** - Context from past solutions
5. **Set up aliases** - Faster access to common searches

---

## 🔗 Full Documentation

See `CHAT_HISTORY_SETUP.md` for:
- Database schema details
- Integration with settings
- Troubleshooting
- Performance notes
- Privacy & security

---

## 🎓 Example Workflow

```bash
# Day 1: Solve authentication problem
python3 ~/.claude/chat-history-manager.py log \
  "How to implement JWT?" \
  "Use RS256, store in httpOnly cookie" \
  "src/auth.py" \
  "email_summary"

# Week later: Similar problem, get RAG context
ch-rag "JWT implementation"

# Output shows past solution, Claude uses it for new task
# ✓ Better, faster, informed by your past work!
```

---

## 📞 Support

- **Quick help:** `python3 ~/.claude/chat-history-manager.py`
- **All commands:** `python3 ~/.claude/chat-history-manager.py shortcuts`
- **Full guide:** `cat ~/.claude/CHAT_HISTORY_SETUP.md`

---

**Ready?** Start logging your interactions and unlock RAG-powered assistance! 🚀
